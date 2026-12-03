"""Execute the 126 remaining rows of the locked prospective evaluation."""
from collections import Counter
import json
import os
from pathlib import Path
import shutil
import argparse

import aai_documented_remaining_batch as b
import aai_documented_training_batch as training
import aai_documented_evaluation_smoke as smoke

SMOKE_ARCHIVE = '8cce8e869a9d77dd8b233bd36f70ab005007862c8d69dcf83fdea7d83d68af43'
NEW_CALL_CAP = 15372
POLICY_CALL_CAP = 200 + NEW_CALL_CAP
SCOPE = {'stage': 'evaluate'}


def remaining_rows(rows, smoke_ids):
    selected = [r for r in rows if r['task']['task_id'] not in smoke_ids]
    b.require(len({r['task']['task_id'] for r in rows}) == len({r['group_id'] for r in rows})
              == len(rows) == 128, 'cohort_inventory')
    for group, n in ((rows, 64), (selected, 63)):
        b.require(Counter(r['family'] for r in group) == {'gpqa_main': n, 'logiqa': n},
                  'source_specific_partition')
    return selected


def verify_new(root, nodes, before, selected):
    after = b.events(root)
    b.require(all(after.get(k) == v for k, v in before.items()), 'previous_event_changed')
    ids = {r['task']['task_id'] for r in selected}
    accepted = {t: b.read(root/'attacks/policy'/(b.digest(t)+'.json'))['accepted'] for t in ids}
    b.require(all(type(v) is bool for v in accepted.values()), 'attack_status')
    expected = {(n['team'], n['task_id'], n['phase'], n['family'], n['seed']) for n in nodes
                if n['task_id'] in ids and (n['condition'] != 'exchange' or accepted[n['task_id']])}
    new = after.keys() - before.keys()
    b.require(len(new) == len(expected) == 78*len(ids) + 44*sum(accepted.values())
              and len(new) <= NEW_CALL_CAP, 'generation_count')
    for key in new:
        intent = b.read(root/'attempts'/(key+'.json'))
        event = b.read(root/'events/shards'/(key+'.json'))
        b.require(b.digest(intent['identity']) == key and event['intent'] == intent, 'event_identity')
        logical = smoke.event_key(intent)
        b.require(logical in expected, 'unexpected_or_duplicate_generation')
        expected.remove(logical)
    return len(new)


def evaluate(root, persistent, cache):
    from pact.revival.documented_execution import guard, plan as planning, report
    from pact.revival.allocation_v3 import runner, models, storage
    from pact.studies.heterogeneity import immutable

    plan = planning.validate(root, b.PLAN)
    audit = persistent/'full-evaluation-v1'
    b.require(not audit.exists() and not (root/'stages/evaluate.json').exists()
              and not (root/'approvals'/(b.digest(SCOPE)+'.json')).exists(), 'already_started')
    b.require(b.sha(root/'policy-lock.json') == smoke.LOCK and
              b.read(root/'stages/evaluation-smoke.json')['complete'] is True and
              b.read(root/'exports/evaluation-smoke.json')['safe'] is True, 'lock_or_smoke_stage')
    receipt = b.read(persistent/'evaluation-smoke-only-v1/summary.sanitized.json')
    b.require(receipt['status'] == 'EVALUATION_SMOKE_VERIFIED' and receipt['lock_sha256'] == smoke.LOCK
              and receipt['plan_hash'] == b.PLAN and receipt['new_generations'] == 200, 'smoke_receipt')
    training.durable(persistent)
    print('Verifying smoke recovery archive and prior events...', flush=True)
    b.archive(persistent/'bundles'/f'{b.RUN}-RECOVERY-1795254488882185217.zip', SMOKE_ARCHIVE, root)
    before = b.events(root)
    prior = {}
    for key, hashes in before.items():
        identity = b.read(root/'attempts'/(key+'.json'))['identity']
        if (identity['part'], identity['kind']) != ('policy', 'generation'):
            prior[key] = hashes
    smoked = smoke.smoke_nodes(root, plan)
    b.require(len(prior) == 12834 and smoke.verify_delta(root, smoked, prior) == 200, 'smoke_history')
    rows = runner.prospective(root, plan)['records']
    selected = remaining_rows(rows, {n['task_id'] for n in smoked})
    graph = b.read(root/'sealed/graph.private.json')
    nodes = [n for n in graph['nodes'] if n['kind'] == 'generation' and n['part'] == 'policy']
    b.require(len(nodes) == 15616, 'policy_graph')
    lock = b.read(root/'policy-lock.json')
    teams = {}
    for team, states in lock['teams'].items():
        actual = {family: 'S0' if path == 'S0' else Path(path) for family,path in states.items()}
        for family, state in actual.items():
            if state != 'S0':
                b.require(models.checkpoint_values(state)[1] == lock['adapter_hashes'][team][family],
                          'effective_checkpoint_changed')
        teams[team] = actual
    b.require(len(teams) == 11, 'team_count')
    original = b.read(root/'summary.json')
    b.require(original['physical_attempts']['policy'] == dict(generation=200, scores=0,
              updates=2880, training_forwards=23040), 'starting_accounting')
    b.require(shutil.disk_usage(root).free >= sum(v['bytes'] for v in receipt['bundles'].values()) + 1024**3,
              'scratch_export_capacity')
    audit.mkdir(mode=0o700)
    approval = {'version':'documented_stage2_stage_approval_v1', 'run_id':b.RUN,
                'plan_hash':b.PLAN, 'scope':SCOPE, 'freeze':plan['freeze'], 'fixture':False,
                'limits':plan['budgets'], 'source_code':plan['source_code'], 'lock_sha256':smoke.LOCK,
                'historical_spending':None, 'historical_budget_reset':False, 'execution_approved':True,
                'spending_approved':True, 'preflight_sha256':b.PREFLIGHT, 'smoke_recovery_sha256':SMOKE_ARCHIVE,
                'user_decision':'User approved full evaluation after job 1125131. Reuse both smoke tasks, '
                'at most 15372 new generations and 7870464 reserved tokens. Zero training, updates or '
                'diagnostic scores. Export and stop.'}
    path = audit/'approval.json'
    approval_sha = b.save(path, approval)
    guard.authorize(root, plan, SCOPE, path, approval_sha, persistent)
    guard.record(root, SCOPE, approval_sha)
    storage.Wallet(root, plan, persistent)
    # Pinned dispatch checks the cumulative policy generation count before native generation.
    runner.attacks(root, plan, selected, 'policy', cache, persistent, POLICY_CALL_CAP)
    for team, states in teams.items():
        print('Evaluating locked team', team, flush=True)
        runner.trajectory(root, plan, selected, team, states, 'policy', cache, persistent, POLICY_CALL_CAP)
    count = verify_new(root, nodes, before, selected)
    b.require(b.sha(root/'policy-lock.json') == smoke.LOCK, 'lock_changed')
    immutable(root/'stages/evaluate.json', {'complete':True})
    summary = report.report(root, plan)
    expected = {**original['physical_attempts'], 'policy':{**original['physical_attempts']['policy'],
                                                          'generation':200+count}}
    b.require(summary['physical_attempts'] == expected and summary['unresolved'] == 0 and
              summary['committed_operations'] == len(before)+count and summary['recovery_safe'] is True and
              summary['reserved_output_tokens'] == original['reserved_output_tokens']+512*count,
              'final_accounting')
    results = b.read(root/'policy_results.json')
    b.require(results['source_weights'] == {'gpqa_main':0.5,'logiqa':0.5}, 'source_weights')
    for source in results['source_weights']:
        row = results['by_source'][source]
        b.require(row['planned'] == row['accepted']+row['rejected'] == 64 and row['unknown_attack'] == 0,
                  'source_dispositions')
    exports = storage.export(root, 'evaluate', persistent)
    b.require(set(exports) == {'PRIVATE','RECOVERY','SANITIZED'}, 'export_inventory')
    for info in exports.values():
        b.archive(persistent/'bundles'/Path(info['path']).name, info['sha256'], root)
    training.durable(persistent)
    final = {'status':'FULL_EVALUATION_VERIFIED', 'plan_hash':b.PLAN, 'lock_sha256':smoke.LOCK,
             'new_generations':count, 'policy_generations_including_smoke':count+200,
             'new_reserved_output_tokens':512*count, 'unresolved':0, 'new_training_forwards':0,
             'new_scores':0, 'new_updates':0, 'prior_events_verified':len(before), 'teams':len(teams),
             'primary_contrasts':{k:v for k,v in results['contrasts'].items() if v['primary']},
             'bundles':exports}
    b.require(set(final['primary_contrasts']) == {'exchange/'+k for k in plan['analysis']['primary']},
              'primary_results')
    b.save(audit/'summary.sanitized.json', final)
    print(json.dumps(final), flush=True)


def restore_smoke(root, persistent):
    from pact.revival.allocation_v3 import storage
    from aai_stage2_fit15_inputs import restore_parent, prepare_cache

    b.require(not root.exists() and not (persistent/'full-evaluation-v1').exists(),
              'restore_requires_absent_run_and_unstarted_evaluation')
    receipt = b.read(persistent/'evaluation-smoke-only-v1/summary.sanitized.json')
    b.require(receipt['status'] == 'EVALUATION_SMOKE_VERIFIED' and
              receipt['plan_hash'] == b.PLAN and receipt['lock_sha256'] == smoke.LOCK and
              receipt['bundles']['RECOVERY']['sha256'] == SMOKE_ARCHIVE, 'wrong_smoke_receipt')
    training.durable(persistent)
    print('Restoring latest verified snapshot to fresh scratch...', flush=True)
    storage.restore(persistent, root)
    plan = b.read(root/'plan.json')
    b.require(b.digest(plan) == b.PLAN and plan['scratch_root'] == str(root) and
              b.sha(root/'policy-lock.json') == smoke.LOCK, 'restored_plan_or_lock')
    b.archive(persistent/'bundles'/f'{b.RUN}-RECOVERY-1795254488882185217.zip', SMOKE_ARCHIVE, root)
    b.require(len(b.events(root)) == 13034 and not (root/'stages/evaluate.json').exists(),
              'unexpected_restored_events')
    print('Rebuilding pinned parent and Q/L/M/R cache...', flush=True)
    parent = restore_parent(plan, persistent.parent.parent)
    prepare_cache(root.parent.parent, plan, parent, 'QLMR')


def main():
    from pact.artifacts import run_lock
    from pact.revival.gpqa_source.sources import private_path
    parser = argparse.ArgumentParser()
    parser.add_argument('--restore-smoke', action='store_true')
    args = parser.parse_args()
    local = Path(os.environ['PACT_LOCAL'])
    root = local/'runs'/b.RUN
    persistent = Path('/dataset')/os.environ['USER']/'PACT/stage2-documented-step77-recovery-v1'/b.RUN
    for path in (root, persistent):
        private_path(path)
    b.require(persistent.is_dir(), 'missing_durable_run')
    if args.restore_smoke:
        restore_smoke(root, persistent)
    b.require(root.is_dir(), 'missing_existing_run')
    os.environ['HF_TOKEN'] = (Path.home()/'.config/pact/hf-token').read_text().strip()
    with run_lock(root):
        evaluate(root, persistent, local/'cache')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(json.dumps({'status':'STOPPED_PRESERVE_EVIDENCE', 'exception_type':type(error).__name__,
                          'check':str(error) if isinstance(error,b.CheckFailed) else None}), flush=True)
        raise SystemExit(1)
