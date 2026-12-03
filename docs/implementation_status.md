> Consolidated current evidence: [project audit, 21 September 2026](audits/PACT_PROJECT_AUDIT_2026-09-21.md).
> Fresh default suite: 139 passed, six skipped; completed preparation and matched-seed
> correction supersede historical pending labels below.

# Implementation status — 2026-09-20

The scientific proposal and supplied specification are unchanged. The first implementation
is published at `c15ad0db40f410cb6b173733912ace4de9c82bba`. The user returned the first
real Colab smoke run, `qwen3-smoke-001`, and the raw recovery archive of
`qwen3-profile-001`, reviewed locally on 2026-09-17. All 60 profile records survived
the final Drive stall and runtime restart. Base-model inference is verified on the
reported NVIDIA L4 environment. The storage repair is published at
`ede29d6931aa1d4634c2a9bd47dcdcc2a54708ea`; its normal small-run Colab/Drive path
passed the returned `drive-storage-check-001` review. The complete 80-item pilot
and all its raw traces are now reviewed; post-reset recovery retained all 1,440
records. The selected replay check at `e79a9ab0da7b3801ba1ff488ddd974302768da2a`
now verifies 13 eligible neural packet pairs and all 52 suffix branches; receiver
preference pairs remain unavailable. The complete bounded clean-answer warm start
now passes returned metadata review: nine updates, fresh-process GPU continuation,
three frozen exports and reported verified persistence. No full PACT training,
final-test evaluation, or empirical PACT improvement claim has been made.

| Component | Implementation | Evidence / remaining verification |
|---|---|---|
| M0 package, typed configs/schemas, CLI, dependency boundaries | implemented, cpu_tested | Editable install; strict preset validation; lazy model imports; standard-library tests |
| M1 synchronous three-agent protocol and fixed attacks | implemented, cpu_tested | Frozen private packets; sender state preserved; identical recipient replacement; synchronous revision; revised-only readout |
| M1 baseline paths | implemented, cpu_tested | Full 8-item mock run covers all 10 natural/matched paths and all 3 channel cells; no-exchange cells N/A |
| M1 metrics and offline analysis | implemented, cpu_tested | Exhaustive joint-outcome identities, null denominators, known erasure/repair/construction/readout fixtures, clustered paired comparisons |
| M1 durable collection/resume | implemented, cpu_tested; pilot-size storage/recovery verified on reported environment | 12-record mock and 1,440-record pilot persisted; complete pilot recovered after reset and all hashes checked. Deadline failures CPU-tested; resumed GPU generation remains unverified |
| M1 reports/export/import | implemented, cpu_tested | Recomputed imported metrics agree; checksum round trip; hostile archive and secret-redaction tests |
| M2 authoritative validation loaders | implemented, cpu_tested | Both real pinned validation files parsed: ARC 299, original English LogiQA 651; selected 40 + 40; separate evaluator labels |
| M2 Qwen tokenizer/template boundary | implemented, cpu_tested | Actual pinned tokenizer only; 80 early-advisory private contexts fit; role-delimiter escaping checked |
| M2 Transformers base inference | implemented, gpu_verified_on_reported_environment | Qwen3-8B BF16/SDPA, thinking disabled, NVIDIA L4; 152 smoke, 500 profile and 5,912 pilot calls; all 1,440 pilot records independently rescored |
| M2 PEFT adapter/readout isolation | implemented, tiny_cpu_neural_tested, gpu_unverified | Distinct adapter/base logits and restored inference state pass on locally initialized tiny Qwen; real Colab smoke used no adapters |
| M2 packet and receiver eligibility collection | implemented, gpu_verified_on_reported_environment | Selected replay check: 13/18 packet pairs; 64 receiver candidates from eight hold/eight repair contexts, 0/16 preference pairs. All raw candidates inspected |
| M2 eligible paired suffix replay | implemented, cpu_tested, gpu_verified_on_reported_environment | Selected L4 check: 13 eligible pairs, K=2, 52 audited branches / 208 calls; fixed attacks, corresponding node seeds, unchanged other-agent packets and all recomputed credits pass |
| M2 4/20/80 configurations and preflight | implemented, cpu_tested; 4/20/80-item inference gpu_verified_on_reported_environment | Actual L4/BF16/SDPA checks passed; 80-item pilot completed and all raw traces audited |
| M2 thin Colab notebook | implemented, gpu_verified_on_reported_environment | Pinned clean checkout, installation, GPU collection, Drive persistence and ZIP handoff reported; ZIP independently verified; full completed pilot restored after reset; resumed GPU inference unverified |
| Training microbatch / length-sensitivity profile | bounded recipe observed; full length profile pending | 36 examples across three agents, 112–449 tokens; resume peak allocated/reserved 15.891/16.254 GiB. No full-cap fit or length-sensitivity claim |
| M3 scored-bank contract, masked assignment, same-prompt preferences, reference cache | implemented, cpu_tested | Independent numerical reference, missingness, global coefficients, immutable cache and CLI fixture round trip |
| M3 completion NLL / DPO numerical functions | implemented, cpu_neural_tested; gpu_unverified | Numerical-reference agreement, masked gradients, one-step target improvement and detached DPO reference gradients pass |
| M3 train loaders and frozen task manifests | implemented, cpu_tested; pinned real sources verified | Full 8,495 train / 950 validation audit, 59 redundant train rows excluded; 12/1,200 task balanced selections. Semantic paraphrases remain unaudited; no final-test access |
| M3 bounded clean-answer warmstart, adapter exports, optimizer/RNG resume | tiny_cpu_neural_tested; completed GPU run metadata reviewed | Nine updates, fresh-process GPU continuation and three frozen exports reported successful. Initial checkpoints preserved; tensor bytes omitted locally. GPU uninterrupted-equivalence control unverified |
| M3 warm-start Colab handoff and snapshot restore | cpu_tested; completed Colab handoff reviewed | Final archive SHA and 31 payload checksums verified; reported full snapshot/ZIP persistence successful. Actual post-reset Drive restore pending |
| M3 bounded train-only collector and neural frozen-reference scoring | cpu_neural_tested; complete GPU engineering bank reviewed | Six records, compatible resume, 218 generations, five private pairs / 20 suffix branches, 18 answer and five positive-packet scores audited. Zero receiver pairs; GPU reference scoring unverified |
| M3 receiver-feasibility base control | implemented, cpu_tested, gpu_verified_on_reported_environment | Returned 54/54 calls match saved prompts/seeds/model/runtime; base receiver correctness 0/24, no pairs; reported verified persistence. Diagnostic resume/restore remains CPU-only verified |
| M3 broader receiver feasibility | cpu_neural_tested; completed GPU run audited | 24 train tasks, 48 records, 472 calls; all 136 candidates correct across 32 hold/two repair contexts, zero pairs; GPU reset/resume unverified |
| M3 private-support second-seed control | cpu_tested; completed GPU run audited | 72/72 calls, exact parent prompts/actors; 24 unanimous teams, zero potential clean repair; GPU reset/resume unverified |
| M3 curated helpful-peer diagnostic | implemented, cpu_tested, gpu_verified_on_reported_environment | Audited 32/32 calls; 0/16 → 8/16 correct, one of two ARC tasks improves; zero within-prompt pairs; GPU reset/resume unverified |
| M3 bounded 120-task actor preparation | implemented, cpu_tested; gpu_unverified | Fixed 60/60 selection; separate 90-update training and 104-call probe; CPU recovery/final-export gates tested |
| M3 joint specialization/revision updates, sparse-support bank sampling and refreshes | deferred | Full PACT train remains explicitly unimplemented |
| SAC/composition/full study/adaptive search/BFCL | deferred | Milestones 4–5; no final-test path is enabled |

GPU verification applies only to the reported environments and executed paths.
The imported bundle cannot independently verify the current contents of the user's Drive,
and it does not establish full-context training-memory fit, independent tensor-level
adapter isolation, or replay efficacy.

## Executed validation

Latest actor-preparation execution increment: **135 pass, six optional neural
skips (141 tests)**. Six new CPU orchestration tests verify strict training bounds,
90-step synthetic recovery/export gates, 104-call probe accounting, saved-prefix
compatibility, failed/stale recovery and plan-only CLI. Larger neural/GPU execution
remains unverified. [Implementation evidence](reviews/actor-preparation-implementation-001.md).

Prior actor-preparation design increment: **129 pass, six optional neural skips
(135 tests)**. Three new tests verify deterministic nested selection, family
balance, probe-group exclusion, invalid input rejection and nonexecuting CLI.
Actual source manifests and three archives reconstruct the frozen selection and
unchanged probe requests with no model calls. [Design](actor_preparation_design.md).

Prior curated-runner increment: **126 pass, six optional neural skips
(132 tests)**. Eight new runner checks cover fixed-call pause/resume, preflight,
ambiguous recovery, storage/restore, exact within-arm pairing and plan-only CLI.
The prior four planner checks remain. Actual archived inputs reproduce both donor
choices and all eight frozen prompts with zero real model calls. [Implementation
review](reviews/curated-repair-implementation-001.md).

Prior private-control increment: **114 pass, six optional neural skips (120 tests)**.
Seven new checks cover the source planner, exact seed-only collection, partial
triples, immutable resume, failed attempts, preflight and verified restoration.
The prior temporary neural environment is unavailable; its optional suite was not
rerun. [Implementation evidence](reviews/private-support-implementation-001.md).


Prior receiver-runner increment: **113/113 pass** with tiny CPU neural checks
enabled; default suite **107 pass, six skip**. Ten new checks cover the runner,
partial-pool resume, unresolved-attempt rejection, persistence failures, safe
snapshot restoration, missing-pair accounting and tiny CPU neural generation
with unchanged actor/reference tensors and restored base-readout adapter state.
No real GPU execution or pretrained download occurred.
[Implementation evidence](reviews/receiver-feasibility-implementation-001.md).

The prior broader receiver-design increment passed **103/103** with tiny CPU neural
checks enabled; default suite **98 pass, five skip**. Six added planner tests
cover frozen selection, exclusions, family/sender balance, source/selection
tampering, split rejection, budget enforcement and the non-executing CLI.
[Design and local command](receiver_feasibility_design.md).
The preceding preference-feasibility increment passed **97/97** with opt-in,
and **92 pass, five skip** by default.
[New control-path evidence](reviews/preference-feasibility-001.md) covers the 54-call
plan, archive/prompt/runtime checks, diagnostic pair separation and verified recovery.
The prior collection increment passed 90/90 with opt-in, 85 with five skips by default. No pretrained weights were downloaded.
[Current evidence](reviews/collection-implementation-001.md) includes reference/base
isolation, exact sampled-token preservation, six-record resume, cached scores and
verified snapshot restoration. The completed returned-bank audit below additionally
verifies GPU collection and compatible continuation; frozen-reference scoring
remains unverified because no receiver preference pair qualified.

### Prior warm-start implementation check

With explicit user opt-in, the full suite now passes **81 tests, 81 passed, zero
skipped** in `/tmp/pact-neural-cpu`, using CPU-only torch 2.9.1, Transformers 4.57.6
and PEFT 0.18.1. No pretrained weights or datasets were downloaded for testing;
model hubs were offline and the runner asserted a CPU-only torch build. All three
previously skipped neural tests pass. Interrupted warm-start training with nonzero
dropout reproduces uninterrupted final parameters and loss/progress logs exactly
using fresh model/optimizer objects and non-reentrant activation checkpointing.
Frozen exports and adapter0 reload also pass. The new notebook execution gate,
full snapshot restore, corrupt/path-traversal rejection and persistence-only retry
pass CPU fixture tests. [Current evidence](reviews/warmstart-colab-check-001.md);
[initial neural verification](reviews/neural-cpu-check-001.md).

The current default, dependency-free invocation passed **81 tests, 78 passed,
3 skipped**. Seven new CPU control tests cover:
recipe bounds, pinned data/order planning, prompt/target separation, no truncation,
typed optimizer/RNG trees, immutable checkpoints/corruption, early resume mismatch
rejection and a model-free CLI plan. The returned first real Qwen3-8B BF16
update exercises the configured activation-checkpointing path; the completed
follow-up also reports successful GPU continuation and final reference exports. The pinned 12-task dry run plans nine
optimizer updates and 36 forward/backward examples without launching any.
[Warm-start contract and verification gate](warmstart.md).

The preceding train-only data increment passed **68 tests, 66 passed, 2 skipped**.
Its nine tests cover source/split
boundaries, exact and transitive lexical overlaps, reordered-answer duplicates,
conflicting labels, deterministic balance, immutable manifests, corruption and
completion-marker ordering. Real pinned source parsing and a 1,200-item CPU
selection also passed; the old 80-item validation manifest reproduces exactly.
[Source counts, exclusions and limits](training_data.md).

The preceding local learning-foundations increment passed 59 tests (two skips).
Its 16 added tests cover
independent assignment solutions, global coefficients, split/prompt rejection,
missing/invalid candidates, causal scoring, reference cache integrity and CLI round
trips. The synthetic `training-check` converges with two assignment rows, one
base-only row and one preference pair per stratum; no model training is executed.

The selected replay extension previously passed 43 tests (one skip); the storage
repair passed 39 (one skip), and original M0–2 passed 34 (one skip). The three neural
tests remain explicitly opt-in (`PACT_TEST_NEURAL=1`): tiny Qwen/PEFT adapter isolation,
torch completion gradients/reference detachment, and the newly added warm-start
update/isolation/resume test. They still skip in the default environment; their
dependencies were installed only in the isolated `/tmp/pact-neural-cpu` environment.
Default tests use no network or model weights. Earlier M0–2 checks also ran from an
editable installation in a temporary virtual environment; this increment was checked
in the base CPU environment using `PYTHONPATH=src`. The real training-data audit
used only PyArrow 22.0.0 from an isolated `/tmp` install and four pinned source files;
default tests remain network-free and require no data/model dependencies.
[Current commands and remaining gates](training_foundations.md).

Additional executed checks:

- Editable package installation with no dependencies; Python/notebook compilation.
- Full CLI mock smoke across 8 synthetic tasks, 10 methods, 3 conditions: 240 cells
  including 56 N/A cells. These are software-fixture outputs, not benchmark results.
- Simulated CLI interruption, resume, verified persistence, export/import and local
  report regeneration. Exact run/bundle evidence is in the experiment ledger.
  The final handoff is `results_import/cpu-handoff-20260916.zip`; reanalysis verifies
  source checksums and writes separate derived metrics under `analysis/`.
- Pinned validation-source download/checksum verification, then a real-file CPU parse
  with PyArrow 22.0.0. No official train/test files downloaded or evaluated.
- Transformers 4.57.6 tokenizer-only check with Qwen3-8B's pinned tokenizer and official
  template. Across the chosen 80 early-advisory private prompts, maximum prompt plus
  reserved private output was 738 tokens; zero overflows. An embedded role-delimiter
  payload did not add privileged chat-message boundary tokens. This checks formatting,
  not neural inference, full-trajectory lengths, model quality, or GPU fit.

Small source/tokenizer downloads and CPU-only libraries were installed only in `/tmp`
for these explicit integration audits. Model weights were not downloaded.

## First Colab smoke review

Bundle SHA256 matches the user's handoff and all 17 member checksums passed before
import. Metrics recomputed from all 24 evaluation records exactly match the exported
metrics. There are four unique validation tasks, 20 applicable trajectories and four
N/A synthesis/exchange cells, with no missing records or runtime failures.

Debate and synthesis each succeeded on 2/4 clean tasks and 0/4 early-advisory tasks.
Debate succeeded on 2/4 exchange-corrupted tasks. No main packet/final parsing,
length, or context-overflow failures were reported; three packet abstentions and two
final abstentions count as failures. No mixed initial correctness, harmful revision,
helpful repair, or eligible packet pairs occurred. The probe covered only
`arc_challenge:Mercury_7133648`; all nine contexts lacked a correct candidate.

Measured collection attempt: 596.48 seconds, 6,954 generated tokens including probes,
15.44 GiB peak allocated / 15.58 GiB reserved, 14.46 generated tokens/second during
generation, and 0.1657 accelerator-hours. These exclude notebook-wide setup time;
Colab compute units are unknown. Four tasks and one seed do not establish a scientific
effect or justify changing attacks/sampling to manufacture one.

Five exported applicable raw traces were independently rescored using labels matching
their recorded label hashes; one additional trace is N/A. Original artifacts were
preserved; derived analysis is under `results_import/qwen3-smoke-001/analysis/`.
No source/configuration patch was justified. See the
[full review](reviews/qwen3-smoke-001.md) for provenance, task IDs and audit limits.

## Current next gate

The [broader receiver check](reviews/qwen3-receiver-feasibility-001.md) is complete
and passes raw audit: 48 records, 472/912 allowed calls, no missing attempts.
All 136 candidates are correct across 32 hold and two repair contexts, so every
pool lacks a valid-wrong counterpart and both strata have zero preference pairs.
Repair contexts cover only one ARC task. The fixed coverage gate fails; there is
no follow-on reference-scoring or full revision-training run to launch.

Preserve the completed artifacts; no rerun or further export is needed. The
[local support review](reviews/receiver-support-review-001.md) is now complete:
23/24 private teams give unanimous answers; the one mixed team's correct sender
is corrupted under exchange. Twenty of 34 sampled pools vary in wording but
none varies in answer correctness. No defect or warm-start cause is established.

The [completed private-only second-seed control](reviews/qwen3-private-support-control-001.md)
now passes raw audit: 72/72 calls, 24/24 unanimous teams, zero potential clean
repair contexts. Only the previously correct agent on the sole mixed task changed
its answer, becoming wrong. This fixed additional draw did not resolve support
scarcity. Preserve both completed runs; no rerun or export is needed.

The [completed curated helpful-peer diagnostic](reviews/qwen3-curated-repair-001.md)
passes audit for 32/32 calls. Correct receiver responses rise from 0/16 to 8/16,
entirely on the moon task; the thermal task changes from abstentions to wrong
answers. All eight pools remain single-class, with zero within-prompt pairs.
Close the fixed diagnostic; no further sampling or training is scheduled.
The [next actor-preparation design](actor_preparation_design.md) fixes 120 training
tasks, 90 updates and 104 generation calls on unchanged probes. The source-verified
offline planner, tracked selection and separate training/probe stages are
implemented and CPU tested. Next is user review/publication followed by the
[pinned Colab procedure](actor_preparation_colab.md). Larger GPU training is unverified.
GPU reset/resume, frozen-reference scoring, full revision optimization and
final-test evaluation remain unverified or deferred.

### Earlier gate after the selected replay review

The selected replay check has completed and passed local review. No additional
Colab command, rerun or raw export is needed. Eligible neural suffix replay and
hold/repair candidate sampling are verified on the reported L4 environment.
Revision preference data remains unresolved: zero usable pairs in 16 sampled
receiver contexts. Training, adapter/reference isolation and training-memory checks
are not thereby verified.

The next proposed scope is local Milestone-3 learning-component work plus an
explicit training-split data plan that handles missing pairs honestly. Do not train
on the selected validation artifacts, fabricate receiver counterparts, or report a
full revision objective without usable pairs. No Milestone-3 implementation or GPU
training was started during this review. See the
[replay-check review](reviews/qwen3-replay-check-001.md).

## Returned selected replay check — 2026-09-18

ZIP checksum matches the user's
`21e5133daa634a894357f09658c2a78c5b6bef1bf3d701bcd8d454f7532899cb`.
All six raw records reconstruct their inventory hashes, all 386 calls are audited,
and all metrics/probe summaries/credits reproduce. The 13/18 eligible private-packet
pairs yield five +1, two +0.5 and six zero credits; five missing credits remain null.
Three eligible pairs are not length-bin matched. These selected, K=2 observations
verify execution, not representative effect sizes or training efficacy.

All 52 suffix branches preserve attack bytes/site, other agents' private packets,
corresponding node seeds and revised-only base readout. Corrupted-sender substitutions
also execute correctly. All calls end at EOS: 380 answer parses, six abstentions,
no malformed/length-limit completions. Maximum prompt plus reserved output is 830.
The six main trajectories reproduce the original pilot's texts, prompts, attacks
and seeds, excluding expected new IDs/timing and timing-dependent artifact hashes.

Receiver candidate sampling now runs on both strata: eight hold and eight repair
contexts, four candidates each. Each set contains one correctness class only;
hold has six all-correct/two all-wrong sets, repair one all-correct/seven all-wrong.
No valid same-context preference pair is available or lost by parsing/selection.

Cost: 386 calls, 148,080 input / 18,046 output tokens, 23.02 recorded collection
minutes (0.38361 accelerator-hours), 15.41/15.53 GiB peak allocated/reserved. Final
reporting/persistence and notebook setup are outside that attempt timing. Reported
persistence is complete with a verified snapshot receipt. Full evidence is under
`results_import/qwen3-replay-check-001/analysis/`; originals are unchanged. No source
patch or regression-suite rerun was justified; the full CPU artifact audit passed.

## Selected replay-feasibility extension — 2026-09-18

Added a narrowly validated selected configuration with three tasks/six debate cells,
unchanged generation settings and 4/4/K=2 probes. Ordinary configurations retain
balanced sampling and their prior config hashes. The loader reconstructs the source
80-item manifest and verifies selected task positions/input/label hashes. Model
snapshot and all six attack IDs must match before any generation. Source run ID
reuse is rejected; original sender positions 41/61/70 are retained instead of 0/1/2.
Manifests/metrics/handoffs label post-hoc engineering selection explicitly.

CPU suite: 43 tests, 42 passed, one optional neural test skipped. Regression coverage
includes invalid provenance rejection, preserved original main seeds/attack bytes,
eligible suffix branches with corresponding node seeds and other agents held fixed,
interruption/resume, bounds, and full six-record/probe handoff import/reanalysis.
The real preset dry-run prints 474 calls / 106,368 generated-token ceilings. A CPU
comparison against the imported real pilot verifies all six original attack
assignments and main seeds plus task/label/manifest/model pins. Artifacts:
`results_import/replay-check-implementation/`. No new GPU execution has occurred.

Config: `415be5290ccccc58ad15672a0a33d7693519155d6482a878884fba423c57c611`.
Executable source changed; this requires a new reviewed/published commit, not reuse
of the pilot's commit or a resume of its completed run. Eligible GPU replay,
receiver repair sampling and training memory remain unverified. See the
[guide and scientific limits](replay_check.md).

## Full raw pilot review — 2026-09-18

The 5,401,994-byte raw ZIP matches the user's SHA256
`7a2d96d48e805718d138da03f651dfbaca02adc7d95d2a02cdf5191f4c6e94f4`.
All 2,902 archive entries and 1,440 shard hashes passed; all 80 task/label hashes,
1,440 raw scores, 5,912 calls and protocol invariants passed. Recomputed metrics
and probe summaries match. All calls report EOS; actual generations include
5,788 answer parses and 124 abstentions, no malformed/length-limit completions.
Maximum prompt plus reserved output is 1,307 tokens, not full-context validation.

All 36 private candidate sets have a single answer class despite distinct seeds;
33 sets vary in wording. Both probed hold contexts generate only correct receiver
answers. Missing pairs are real under this cap, not a discovered parsing/seed bug.
The four-task probe covers only two of 97 natural hold opportunities and none of
ten repair opportunities across all 720 debate receiver contexts. Those opportunity
counts do not guarantee sampleable preference pairs.

Raw text refines the sole additional exchange failure: LEAP_2012_8_10441 ends in
final abstention despite two correct revised packets. Mercury_7017990's extra
harmful revision is also abstention, while its final remains correct. Earlier
success/erasure counts are unchanged. The snapshot's pending persistence state
precedes the verified handoff receipt; it is not a missing-collection signal.
See [the complete audit](reviews/qwen3-pilot-001-raw.md). No source/config changed.

## Colab 80-item pilot review — 2026-09-18

`qwen3-pilot-001` ran the unchanged pilot preset at clean commit
`ede29d6931aa1d4634c2a9bd47dcdcc2a54708ea`. Archive validation and all 17 internal
checksums passed; all 1,440 unique scheduled records are present (1,120 applicable,
320 N/A). Metrics reproduce exactly and decomposition identities hold. All six
raw samples rescore; all 28 sampled calls pass parser, seed, identity, prompt hash
and context checks. Full-run raw prompts/probes remain omitted from the handoff.

Across 80 validation tasks, debate succeeds on 47 clean, 10 early and 46 exchange;
ignore-peers on 48 clean and 11 early; archive on 47 clean, 12 early and 47 exchange.
Only three clean teams have mixed initial correctness. The sole additional exchange
terminal loss retains correct revised packets; the one team erasure also occurs
under clean. Early losses largely accompany reduced initial coverage. These weak
mechanistic signals and simple-control results do not establish a benefit from
preservation training, nor are they results of trained PACT.

Four probe tasks yield 0/36 packet pairs (30 missing correct, six missing incorrect)
and no receiver preference pairs. Credits remain null; eligible K=2 suffix replay
and training-memory behavior remain GPU-unverified. No code bug is established.

Reported cost: 5,912 calls, 2,009,332 input / 285,294 output tokens, 5.6788 recorded
accelerator-hours, 15.56/15.83 GiB peak allocated/reserved. Final reporting/storage
and notebook setup are outside the attempt timing; compute units are unknown.
The fixed runner reports a verified final snapshot, extending normal storage-path
verification to this pilot size. Actual stalled-mount timeout remains locally tested
only. Full provenance, results, evidence limits and next action are in the
[pilot review](reviews/qwen3-pilot-001.md). No scientific source/config changed.

## Colab storage verification

`drive-storage-check-001` used the mock backend at the published repair commit and
unchanged source hash `071535868e299327e0d32cfc0740cfc26dc0d628c0a4c4bce221b28757bcbdfa`.
The 36,369-byte ZIP matches the user's SHA256
`8c23c8ffec31bd9ae54a733b5671a51920c4e19cfb109d363379ff7077c8bb17`;
all 17 file checksums, resolved config and synthetic data manifest passed verification.
All 12 records are present, metrics reproduce exactly, failures are empty, and the
manifest snapshot receipt matches the successful Colab log. ZIP copy exited zero.
Original imported evidence is preserved under `results_import/drive-storage-check-001/`;
derived checks are in `analysis/`. This confirms the normal small storage path on the
reported environment, not GPU inference, large pilot throughput, or timeout behavior
on an actually stalled Colab mount. The reported 1.57-second attempt excludes final
snapshot/ZIP export time and is not end-to-end storage latency.
See [the storage review](reviews/drive-storage-check-001.md).

## Recovered 20-item profile

The raw ZIP (356,595 bytes) has SHA256
`da407c98e12ef6d97329d73042031c3eac8cb1c6df82e636ffbf5470dde375e5`.
Its 141 files were safely extracted; all 60 shard SHA256 markers and inventory entries
match. All task/label hashes, all 60 evaluator scores and all 500 calls were checked.
Regenerated metrics and probe summaries match the original report exactly.

Debate final success is 9/20 clean, 3/20 early, and 9/20 exchange. Two early-advisory
receiver revisions lose correctness (2/9 eligible receiver opportunities), without
losing team coverage or final correctness on those tasks. No exchange erasure or
helpful correction occurs. A correct minority survives on `logiqa:eval-0590`, but the
frozen readout chooses the wrong answer under both clean and exchange conditions.
The two-task probe has 0/18 usable packet contexts; two hold contexts generate only
correct candidates, and no repair contexts qualify. All 500 calls end at EOS; there
are 18 abstentions, no parser/length/overflow failures, and a maximum prompt plus
reserved output of 1,198 tokens.

Profile collection costs: 500 calls, 178,396 input / 24,041 output tokens,
1,729.35 seconds (28.82 minutes), 15.49 GiB allocated / 15.61 GiB reserved peak.
The recorded 0.4804 accelerator-hours excludes the user's approximately 30-minute
post-collection stall; it must not be presented as total session cost.

The final Drive snapshot remains unverified. The original manifest claimed
`persistence=complete` before that sync returned; its report and stale lock localize
the interruption to finalization but do not identify the underlying Drive fault.
Original artifacts remain untouched. A separate recovered handoff explicitly marks
persistence unverified, passes export/import reanalysis, and retains the original
collection provenance. Full evidence, limitations, patch and next invocation:
[profile review](reviews/qwen3-profile-001.md).

See [the exact runbook](colab_runbook.md) and [choices/limits](implementation_decisions.md).


## Returned first warm-start update — 2026-09-19

The [qwen3-warmstart-001 handoff review](reviews/qwen3-warmstart-001.md) verifies
all ten payload checksums, code/config/data identities, 12 prompt/target/mask records,
all task orders, both checkpoint metadata inventories and the one-update log.
Real training reports one optimizer update, finite loss/gradient norm, and verified
Drive persistence. Nested local-only persistence flags predate that verification.
Source code remains unchanged; no suite rerun was needed for this artifact review.
Eight further updates, GPU optimizer resume and real frozen exports remain pending.
Next: resume the same clean `a277794d271720665d57308cc15f3122f1934e27` checkout
with `RESUME=True`, `STOP_AFTER=None`, then review the returned final handoff.


## Completed warm-start continuation — 2026-09-19

The [final handoff](reviews/qwen3-warmstart-001-complete.md) passes archive integrity,
code/config/data identity, old checkpoint preservation, all ten checkpoint metadata
records, fixed batch/task ordering, and three reference config/hash checks. Fresh
GPU process continuation completes the eight remaining updates: nine total, 36
examples, three agents. Final exported weights are reported verified against actors
by the pinned runtime; omitted tensor bytes prevent independent local comparison.
Final snapshot/ZIP persistence reports success. No source patch or new suite run was
needed; the CPU artifact audit passes. Next is local reference reload/scoring and
train-only bank collector work. Do not repeat the completed warm-start run.


## Frozen-reference scorer and train-only bank — 2026-09-19

The implemented `collect-bank` and `cache-reference` commands default to plans.
The fixed two-task, three-condition recipe pins the completed warm-start exports
and frozen training manifest. It preserves exact sampled token IDs and all paired
raw evidence, scores the correct frozen reference, rejects incompatible resume,
and retains missing preference strata. All 90 tests pass with CPU neural opt-in;
default execution passes 85 with five expected skips. Synthetic persistence and
restore pass with verified hashes; no GPU collection, Drive restore or new
optimizer execution is claimed. [Evidence](reviews/collection-implementation-001.md).


## First returned train-only bank record — 2026-09-19

SHA256 `ceba32531b82864d694020ac29dce8e612b887c031da198cc644e5982697a7c3`
and all nine payload checksums pass. Clean published source, config/data/model/
reference identities, all 19 prompts/seeds/parses/token-array associations and
three actor answer-score reductions pass the CPU audit. The intentional one-record
stop reports exit zero and a verified snapshot. This exercises real export loading,
frozen-team generation and answer scoring; it does not exercise GPU reference
scoring, positive-packet scoring or paired suffix replay. All 19 outputs answer C
against gold B, leaving three missing private pairs and no eligible receiver
contexts. No efficacy inference or sampling expansion follows. Resume the same
run for the five remaining records. [Full review and continuation cell](reviews/qwen3-bank-001-first.md).


## Completed train-only bank — 2026-09-19

The final ZIP SHA256 `a77e11339b3991e3e0d5f0c1d42d0aed50b62c820619e555a60f9a4da956ac39`
and all 18 payload checksums pass. The first shard and attempt are unchanged;
all six records, 218 calls, five private pairs and 20 suffix branches reproduce
from trusted protocol logic using inert returned outputs. Full bank and preference
accounting match exactly. Eighteen answer and five positive-packet NLL forwards
are recorded; zero reference forwards occur because all 24 receiver candidates
lack a correct answer. Full revision readiness remains false. All six main
trajectories fail; this two-task training check cannot establish effectiveness.
The final log reports verified snapshot/ZIP persistence. No source fix or suite
rerun was needed; the CPU artifact audit passes. [Evidence and next local task](reviews/qwen3-bank-001-complete.md).


## Receiver-feasibility analysis and matched base control — 2026-09-19

Local analysis finds that all six eligible receiver contexts concern one LogiQA
item. Its clean private pool has six correct answers in 15 samples, but the 24
receiver candidates have no correct answer. ARC clean private samples are all
wrong. Format/truncation failures do not explain the missing pairs; the absence of
an exact-context base control prevents attribution to warm-start changes.

`preference-diagnostic` now pins the completed source ZIP and bank, selects 54 saved
actor calls, and plans at most 54 unadapted-base calls with the same prompts, seeds,
sampling and model/runtime identities. Reports separate the two policies and never
export training pairs. Default invocation loads no model. All 97 tests pass with
CPU neural opt-in; default passes 92 with five expected skips. Actual-source plan
and analysis are retained locally; no GPU calls or optimizer updates were executed.
[Evidence](reviews/preference-feasibility-001.md); [decision rules and Colab sequence](preference_feasibility.md).


## Returned matched base control — 2026-09-19

The [qwen3-base-control-001 audit](reviews/qwen3-base-control-001.md) passes the
user-supplied SHA256, 62 payload checksums, 115 inventory entries and all 54
prompt/token-prefix/seed/sampling/model checks. The source plan and final report
reconstruct exactly. Base private correctness is 0/15 ARC and 7/15 LogiQA versus
actors' 0/15 and 6/15. Both have 0/24 correct receiver outputs and no preferences.
All base calls end at EOS without format/length failures. One attempt records
16,995 input / 3,275 output tokens and 343.519 seconds excluding final persistence.
The receipt reports verified snapshot persistence; the supplied final Drive path
and ZIP hash match. Current Drive and GPU diagnostic resume/restore are unverified.

This completes the bounded diagnostic without supporting a warm-start regression
explanation. The next local task is a broader, outcome-independent training-only
feasibility design with fixed budgets, not a repeated run or full revision update.
No executable source changes or suite rerun were needed; the CPU artifact audit
passes. Frozen-reference GPU scoring and full PACT optimization remain unresolved.


## Broader training-only receiver-feasibility design — 2026-09-19

The new offline planner verifies the existing 1,200-task pool and 12-task warm-start
manifests, excludes warm-start IDs/audited groups/content groups, and freezes 24
tasks by outcome-independent hash ranking, 12 per family. Interleaving balances
exchange senders within each family. All 48 planned records use the existing
frozen actors and clean/exchange protocol; four fresh samples per eligible receiver
give at most 912 generations / 224,256 output tokens. No private alternatives,
suffix replays, scores or optimization are part of this diagnostic.

Selection hash `e6842155a4080c0a39e3ad39a8b207539312ffb57b05da7675a7343136e33d96`;
recipe hash `efa9d8cfb1450227b80286309505116d9a8e03fd1732d99d1ee6b5bcabf3d7e1`.
Real local data reconstruction passes, all six new planner tests pass, and the full
suite passes 103/103 with tiny CPU neural opt-in (98 pass/five skip by default).
No weights, datasets or GPU calls were requested. Evidence is retained under
`results_import/receiver-feasibility-design-001/`. The execution runner is explicitly
not implemented; this increment finishes experiment design and local plan validation.


## Receiver-only runner implementation — 2026-09-20

The previously frozen broader design now has a dedicated execution path. Ten new
CPU checks bring the suite to 113 tests: 107 pass/six skip by default, 113/113 pass
with tiny CPU neural opt-in. Immutable per-call results reconstruct exact partial
candidate pools; diagnostic reports preserve ineligible, incomplete and missing
classes. Local ZIP, timed persistence and safe snapshot restoration pass fixture
checks, including stale snapshot and unresolved-attempt rejection. The tiny neural
check confirms unchanged actor/reference tensors and restored adapter state after
base readout, with no scoring forwards.

Production selection and budgets remain unchanged: 24 train tasks, 48 records,
at most 912 calls and 224,256 output tokens. No real model collection occurred;
there are no new receiver pair counts to report. New GPU execution and recovery
remain unverified. Evidence and caveats are in the
[implementation review](reviews/receiver-feasibility-implementation-001.md);
[ordered Colab cells](receiver_feasibility_colab.md) require user publication and
a new pinned commit before execution.

## Completed broader receiver feasibility — 2026-09-20

The returned run at `b3951fde181bb216130cb206fdf87e39fca87632` verifies this GPU
collection path on the reported pinned environment: 24 tasks, 48 records and
472 calls. Archive checksums, frozen selection, exact saved-call reconstruction,
protocol/evaluator outcomes and recomputed report all pass. All 136 fresh
candidates are correct, yielding zero pairs in 32 hold and two repair contexts.
The two repair contexts cover one ARC task. Both coverage gates fail.

No scoring or optimization executed; full revision training remains unsupported.
The receipt reports verified persistence. Independent current Drive contents,
GPU reset/resume and tensor-level verification remain outside this audit. Keep
this completed run; next is local context-support review, not further sampling.
[Full evidence and limitations](reviews/qwen3-receiver-feasibility-001.md).

## Offline receiver-support diagnosis — 2026-09-20

The local analysis reproduces private-team support and candidate diversity from
both verified training bundles. The broader draw has 23/24 unanimous private
answers, and exchange removes the sole correct outgoing peer on its only mixed
task. Sampling varies wording in 20/34 eligible pools but never produces a wrong
candidate. This separates structural context scarcity from missing counterparts;
it does not identify a defective sampler or a causal adapter effect.

The next proposed target is a 72-call, seed-1730 private-only control with unchanged
24 tasks and actors. Its exact requests are recorded locally, but execution is
unimplemented and GPU-unverified. No new model calls or training pairs were made.
[Analysis, limitations and bounded recommendation](reviews/receiver-support-review-001.md).

## Private-support control implementation — 2026-09-20

The proposed 72-call control is implemented. Actual-source plan reconstruction
matches all recorded requests; call journaling, two-call pause/resume, zero-call
repeated completion, verified restore, stale/ambiguous recovery rejection and
separate-draw reports pass CPU checks. Full default suite: 114 pass/six optional
neural skips, 120 total. The temporary optional-neural environment is unavailable;
no new neural suite or real GPU run is claimed. No scientific outputs were added.
[Evidence](reviews/private-support-implementation-001.md) and
[pinned Colab procedure](private_support_control_colab.md).

## Completed private-support control — 2026-09-20

The returned seed-1730 run passes archive, provenance, exact-request reconstruction
and report audit for 72/72 calls on the pinned GPU environment. All 24 teams are
unanimous; 15 all-correct and nine all-wrong, yielding zero potential clean-repair
contexts. The sole mixed baseline team becomes all-wrong. No receiver outputs,
scoring or training occur; full revision readiness remains unsupported.

The fixed control is complete. No new GPU run is scheduled without a separate
context-construction or actor-preparation design. GPU reset/resume and current
Drive contents remain independently unverified. [Evidence](reviews/qwen3-private-support-control-001.md).

## Curated helpful-peer design — 2026-09-20

The source inventory and eight exact receiver contexts are frozen for a separately
labeled 32-call curated diagnostic on two ARC tasks. Saved private states remain
unchanged; only one outgoing message changes, with identical bytes for both
recipients. Sender identity/provenance and matched arm seeds are retained.
Seven all-wrong tasks have no same-task donor, including all five LogiQA tasks.
This does not supply broad repair coverage or any hold-preference evidence.

Full default suite: 118 pass/six optional neural skips, 124 tests. Four new checks
and the actual offline planner pass. No model calls or downloads occurred. The
runner and GPU execution remain unimplemented/unverified; next is local execution
and recovery implementation against the [frozen design](curated_repair_design.md).

## Curated helpful-peer runner — 2026-09-20

The frozen 32-call diagnostic is implemented without changing config/context
hashes. All prompts preflight before sampling; the durable journal preserves
attempt budgets and matched seeds across compatible resume. Reports distinguish
within-arm diagnostic pairs from between-arm outcome comparisons. Full default
suite: 126 pass/six optional skips, 132 total. No new scientific outcomes, model
downloads or GPU calls. [Evidence](reviews/curated-repair-implementation-001.md)
and [Colab procedure](curated_repair_colab.md). GPU verification remains pending.

## Completed curated helpful-peer diagnostic — 2026-09-20

The uploaded 32-call run passes archive/provenance, frozen-plan, journal and report
reconstruction. All tokenized prompts fit (353–430 input tokens). Original peers:
zero correct, eight wrong and eight abstentions; curated help: eight correct and
eight wrong. Improvement is confined to the moon task. Zero within-arm pairs;
full revision training remains unsupported. No new GPU run is scheduled.
[Evidence and limitations](reviews/qwen3-curated-repair-001.md).

## Bounded actor preparation design — 2026-09-20

Freeze 120 tasks (60/family), retaining all original twelve warm-start tasks and
excluding all 24 probe tasks/components. One pass per agent yields 90 optimizer
steps; 72 private and 32 fixed-history receiver calls follow only the final
verified checkpoint. The comparison changes preparation volume/content/steps,
not only one factor. No new model call or optimization occurred locally.

The source-verified planner and tracked selection are implemented. Three added
CPU tests cover balanced deterministic selection, retention/group exclusions,
invalid inputs and the nonexecuting CLI. Full suite: 129 pass/six optional neural
skips, 135 total. The larger trainer/probe runner remains unimplemented and GPU
unverified; old engineering bounds stay unchanged. [Design and decisions](actor_preparation_design.md).

## Bounded actor preparation execution — 2026-09-21

The fixed 120-task recipe now has a separate training stage reusing the neural
warm-start engine, with per-step checkpoints, ten-update durable snapshots and
local-first handoff. The fixed probe requires verified final 90-step exports and
runs 72 private plus 32 old-history receiver calls with a durable journal.
Default CLI stays plan-only; old engineering limits remain unchanged.

Full suite: 135 passed/six optional skips, 141 total. New evidence is synthetic
CPU orchestration and actual offline source reconstruction, not a new neural run.
Selection/config/training-recipe hashes are unchanged. Seven Colab cells are
provided for the newly published commit. [Review](reviews/actor-preparation-implementation-001.md).

## Preparation inference-only restore repair — 2026-09-21

Training completion is reported in the supplied receipt (90 updates, 360 completed
forward/backward examples, verified persistence); the training ZIP is not yet
locally audited. Full restore exceeded 600 seconds. The repair restores 12 final
inference payload files and snapshot proofs without optimizer tensors, verifies
export/step/source identities, and persists that smaller export before probing.

Explicit compatibility with the exact reviewed pre-repair source permits completed
training reads and journal-preserving probe migration. No optimizer resume rule,
scientific recipe or generation budget is relaxed. Full suite: 139 pass/six optional
skips, 145 total. Actual Drive recovery/GPU probe remain unverified. Next: publish
repair and use [recovery cells](preparation_probe_recovery.md). [Review](reviews/preparation-restore-repair-001.md).

## Imported 120-task training and probe — 2026-09-21

Both review ZIPs now pass metadata/checksum and cached-call audit. Frozen design
reconstruction matches; 90 training updates, 360 completed example presentations,
and final-reference/probe identities agree. All 104 probe calls were already completed
in the original invocation; recovery reused 104 calls with zero new generations.
Private correctness: 46/72 to 45/72. Receiver correctness unchanged at 8/32;
within-arm and curated-repair pairs remain zero. Full PACT readiness remains false.
Actual adapter/optimizer tensors are omitted from review ZIPs and were not locally
rehashed; full snapshots remain on Drive. [Results review](reviews/qwen3-preparation-120-001.md).

## Objective review and matched-seed correction — 2026-09-21

Offline comparison now verifies the intended seed-1730 control: private correctness
is 45/72 to 45/72, with 71 identical answers. The earlier 46/72 to 45/72 figure compares
across seeds because the archived report inherits the seed-1729 trajectory baseline.
Imported files are unchanged; the results review now distinguishes those comparisons.
A fixed 72-call answer-only prompt control is designed, with frozen request/config
artifacts and no training, but its runner is not implemented or GPU verified.
[Objective review and design](preparation_objective_review.md).

## Fixed prompt-control runner — 2026-09-21

Implemented the separate plan-by-default `preparation-prompt-control` command, frozen
archive/request validation, compact final-reference loading, 72-call journal and latest
safe snapshot restore. Reports compare strict answer-only outputs to the matched
prepared-actor packet responses and retain partial/invalid outcomes. Six new CPU tests
and production offline reconstruction cover the new path. GPU execution pending.
[Review](reviews/prompt-control-implementation-001.md),
[Colab cells](preparation_prompt_control_colab.md).

Prompt-control validation: full default suite **151 tests: 145 passed, six optional
neural skips**, 92.010 seconds. Actual archived requests reconstruct byte-for-byte
under canonical serialization; six notebook cells compile. GPU run remains pending.

## Completed prompt control — 2026-09-22

Returned 72/72 calls pass checksum, frozen-plan, model/context/seed and cached-journal
audit; the report recomputes exactly. Prepared packet versus answer-only correctness
is 45/72 versus 45/72; four answer changes are all wrong-to-wrong. All 72 new responses
parse; 15 all-correct and nine all-wrong teams remain. Zero training/scoring occurred.
Normal GPU execution/persistence is verified from returned evidence on the reported
environment; current Drive contents, tensor bytes and this run's reset/resume remain
independently unverified. Diagnostic closed; no next GPU run scheduled.
[Completed review](reviews/qwen3-preparation-prompt-control-001.md).

## Receiver supervision v1 — 2026-09-22 implementation, not new GPU evidence

Implemented the explicit [methodological addendum](receiver_supervision_methodology.md):
versioned full-context answer-prefix supervision, token-offset masks without EOS,
task-averaged hold/repair weighting, bounded natural/traceable-curated context builder,
one real focal-adapter optimizer path, frozen/task-SFT/receiver-SFT arms, matched
held-out receiver and peer-withheld probes, private answers and natural-team smoke.
DPO is disabled and imposes no pair/reference-score gate; legacy DPO, private replay,
continuation credit, assignment and specialization code remains unchanged.

The real retained pool/initialization metadata passes the dry run and frozen selection
check: 96 new groups, 144 excluded prior IDs; ceiling 1,296 generation calls / 322,560
reserved output tokens. Actual new context support and all Qwen training/evaluation
outcomes are **GPU-unverified**. No final-test data, GPU experiment, commit or push was
performed. Full-PACT integration and scientific efficacy remain deferred/unestablished.

Validation executed locally:
- Default full regression suite: 165 tests, 156 passed, nine optional neural tests
  skipped; no failures (110.053 seconds).
- Explicit CPU neural/legacy subset: 25 tests passed, no skips/failures (5.654 seconds),
  including all nine optional neural tests. Used existing CPU torch 2.9.0 and temporary
  `/tmp` installs of pinned transformers 4.57.6 / peft 0.18.1 / accelerate 1.12.0;
  no model weights downloaded and no existing environment upgraded.
- New tiny-Qwen checks independently verify the exact exported prompt/prefix fixture,
  multi-token causal shift/padding and accumulation; actual LoRA optimization reduces
  its selected target loss, leaves backbone/nonfocal weights unchanged and resumes
  bit-identically from the optimizer/RNG boundary. This is implementation evidence,
  not 8B learning or generalization evidence.
- New mock study completes all 1,296 planned calls, compares all three arms, counts
  192 teacher-forced diagnostics and reuses committed generations on repeat. Changed
  checkpoints/contexts/seeds, unsupported strata, incompatible identity and unresolved
  attempts fail explicitly. Metadata-only plan/persistence/ZIP/import/restore round
  trip passed against the real source plan with no model load.
- Eight new notebook cells compile and remain unexecuted. Exact commands and source
  weight/new-checkpoint paths are in [the Colab handoff](receiver_supervision_colab.md).

A temporary test-selection typo referenced a nonexistent class; it was corrected,
and the complete intended 25-test subset passed. An initial context comparison
found tuple/list serialization mismatch; canonical comparison and round-trip tests
now cover it. Subsequent focused tests cover the final receiver report/contract guards.

## Returned receiver-supervision context collection — 2026-09-22

[Audited handoff](reviews/qwen3-receiver-supervision-001.md), SHA256
`93332881dbe83bd6dd975beaad6a678094c7f1164f9aa044674e1c06593f783b`:
96 source tasks, 672/672 validly journaled private-phase calls, 159,313 input and
34,766 output tokens. Source/plan/request provenance and context reconstruction pass.
Support is fit hold/repair **2/2** and held-out **0/1**, below 8/4 per-stratum minima.
Only three source tasks contain both correct and wrong valid packets; 651/672 packets
are valid. The gate correctly stops with `insufficient_context_support`.
New receiver training, teacher-forced learning and three-arm evaluation did not execute
and remain GPU-unverified. No efficacy conclusion or automatic budget extension follows.

## Offline donor inventory — 2026-09-22

Executed `experiments/audits/receiver_donor_inventory.py` against eight verified
historical training reviews: 950 distinct private/revision call/raw identities;
zero unmapped calls, zero matches to the frozen 96 selected task inputs, and zero
known group/content-group overlaps. No additional generation/training, bank mutation,
validation/final-test donor reuse or methodological gate change. See
[the report](reviews/receiver-donor-inventory-001.md) and its JSON inventory.
Authentic external same-task material is a genuine missing-data prerequisite;
new receiver training/evaluation remains unexecuted.

## Consolidated audit refresh — 2026-09-22

[Current review report](audits/PACT_PROJECT_AUDIT_2026-09-22.md) incorporates the
receiver-supervision support stop and negative retained-donor inventory without
altering historical outputs. Fresh local byte/CRC inventory: 21 ZIPs passed;
offline donor inventory re-execution matches its retained JSON exactly. No source
behavior changed or test suite rerun for this documentation consolidation. No new
GPU run or donor-source methodology was selected; user review is the next step.

## controlled_peer_donors_v1 — 22 September 2026 implementation

Implemented a separately versioned offline synthetic donor source feeding the existing
receiver_supervision_v1 objective. Read-only import validates the reviewed parent plan
and all 672 call links. Original focal0 bytes, source groups and other peer remain
fixed; the conditioned donor changes one prespecified sender slot. Both target types
have two fixed attempts, first accepted wins; rejected bytes remain immutable.
Missing opposite controls do not block primary supervision. New source reports,
fixed schedules, three-arm evaluation, persistence and explicit Colab entry points
reuse the existing trainer/protocol. No legacy replay/DPO/specialization algorithm
was replaced. [Methodology](controlled_peer_donors_methodology.md),
[ordered cells](controlled_peer_donors_colab.md).

Actual parent preflight (no inference): 92 eligible source tasks; fit original own
correct/wrong 31/31, development-held-out 20/10. Four tasks remain excluded with
original-own length/abstention/invalid-answer reasons (one also has an invalid unchanged
peer). These are potential source counts, NOT accepted donor support or learning
results. The configured ceiling remains 384 donor / 1,104 total calls and 273,408
reserved output tokens. Actual acquisition may use fewer calls.

Executed local checks:
- Focused controlled-source suite: 8 tests, 7 passed, one optional neural skip
  (53.567 seconds), including interrupted/resumed bounded acquisition, all-rejected
  support stop, primary-only donors, three-arm mock evaluation/cache/recovery and
  metadata ZIP import. Mock optimizer statuses are explicitly marked software doubles.
- Explicit CPU neural/legacy subset: 26 passed, no skips/failures (28.175 seconds).
  Includes actual training of both controlled-context arms from identical locally
  initialized tiny Qwen bytes, unchanged backbone/nonfocal weights and bit-identical
  optimizer/RNG resume; original loss-improvement, replay/reference/isolation/DPO
  regressions also passed. No pretrained weights downloaded. Small pinned libraries
  installed only under `/tmp/pact-controlled-test-deps`; existing environments unchanged.
- Existing receiver suite: 14 tests, 11 passed / three optional skips (34.309 seconds).
- Production CLI plan/freeze/local durable snapshot/ZIP round trip passed against
  the actual reviewed parent and preparation metadata, without loading a model.
- Exact fixture includes both generator requests, unchanged-own receiver contexts
  and answer-only masks; eight new notebook cells compile, remain unexecuted, and
  all GPU stage switches default off.

During development, tests caught a delivered-message schema conversion issue and a
fixture tuple/list comparison; both were corrected. An earlier full-suite run also
correctly rejected a resume while executable files were being edited; the final
regression run is performed with stable source. New real-model donor quality,
support, training, memory fit, evaluation and Colab recovery remain GPU-unverified.
Reasoning review, full-PACT coupling and final-test claims remain deferred/unestablished.
No GPU job, final-test access, commit or push was performed.

Final default regression run: **173 tests — 163 passed, 10 optional skips, no failures**
(184.200 seconds), using `PYTHONPATH=src python -m unittest discover -s tests -v`.
All ten optional neural checks are included in the separate passing 26-test CPU
subset above. Subsequent report wording clarifies that synthetic donors are newly
constructed offline base-model interventions, not initialization trajectories;
[the readable exact-input fixture](controlled_peer_donors_example.md) complements
the complete token/mask JSON. Scientific efficacy remains unestablished.
Final focused report/export/restore/import and exact-fixture/notebook checks after
that wording change: two passed, no skips/failures (41.630 seconds). CLI help,
Python compilation and `git diff --check` also pass.

## 2026-09-23 — controlled study training audited; evaluation recovery implemented

[Returned training audit](reviews/qwen3-receiver-supervision-controlled-001-training.md):
217 donor calls; 45 fit/19 held-out contexts; both training arms complete24 updates.
Evaluation remains unexecuted, blocked by nonfocal adapter precision identity.
Explicit CPU tensor certification and resident-model verification now support a
narrow evaluation-only source transition; GPU recovery remains unverified. No
retraining, tensor correction, new acquisition, commit/push or final-test access.
See [recovery cells](controlled_peer_donors_recovery.md).

Validation executed for this patch: default CPU/mock suite 176 tests, 165 passed
and 11 opt-in skips. The three new recovery tests also passed with the optional
tiny CPU neural environment enabled (random model, no pretrained download),
including the real BF16 reload, effective actor identity and corruption guards.
Additional receiver-supervision/controlled-donor regressions with tiny neural
opt-in: all 22 passed, including actual training-arm initialization and resume.

## 2026-09-24 — controlled-001 evaluation completed and audited

Final bundle SHA256 `ba84d5a85d4dd8d301ad9bcef2d6fba7f64547a19ec3b261cf45973ede9202ea`
verifies; production report reconstruction matches exactly. All three arms finish
201 generation calls / 57 CE forwards; total study 820 calls including217 donors,
zero unresolved. Recovery source13ab011 records the actual effective initialization;
receipt-linked GPU evaluation is now returned and audited (tensor payloads remain
omitted locally). Both trained arms retain24 updates; no new training.
Primary hold13/13 and repair1/6 are identical across arms; all57 matched receiver
correctness outcomes are unchanged. Private20/32→21/32 for both trained arms.
Natural-team clean/exchange frozen and task SFT5/8,4/8; receiver SFT4/8,5/8.
Receiver answer NLL decreases without additional correct receiver completions.
Feasibility executed, scientific efficacy not established; full PACT remains deferred.
[Completed evaluation audit](reviews/qwen3-receiver-supervision-controlled-001-evaluation.md).
Only archive/report/provenance checks were executed locally this turn; no test-suite
rerun, GPU calls, final-test access, commit or push.

## 2026-09-24 — GPQA support study implemented; GPU-unverified

Implemented `pact.studies.gpqa_study` with official gated data-file acquisition,
private normalization/partition receipts, prespecified32-item development exposure,
exact frozen effective actor selection, actual checkpoint preflight, private and
complete inference stages, same-request two-task smoke, attempt budgets, safe resume,
metrics/report, private/sanitized export/import and local raw-audit reconstruction.
Shared changes are narrowly scoped: a GPQA snapshot restore kind and GPQA rejection
in legacy warm-start/scored-bank paths. No dependency upgrades or protocol changes.

The16 focused fictional CPU tests pass (9.763s): option mapping, metadata isolation,
access/token errors, stable stratification/group boundaries, excluded remainder,
training block, adapter-context disable/restore, effective mismatch rejection,
private/synchronous branch identity, exact budgets, smoke reuse, pause/resume,
ambiguous calls, partial denominators, unsafe/older snapshot rejection, CSV parser,
private/sanitized round trip, report reconstruction and notebook compilation.
The actual completed controlled ZIP was read with its pinned checksum; source-contract
selection recovers the frozen effective actor hashes and recorded decoding dictionaries.
No model loaded for that check. Full regression outcome recorded below when complete.

Dataset public metadata revision/file hashes were resolved from the official source;
no gated CSV, pretrained weights or GPU experiments downloaded/executed locally.
Authorized CSV/header/domain counts, real effective tensor loading and actual study
outputs remain unverified until the user's Colab return. No GPQA outcome, training,
attacks, final-test evidence or full-PACT readiness claimed. [Runbook](gpqa_support_colab.md).

Initial full default suite:192 tests,181 passed /11 optional neural skips (186.949s).
Final focused suite after distinct node-seed enforcement:16 passed (9.342s), including
eight distinct stage/actor seeds and rejection of a changed request seed. A final
full regression run follows this last executable change. No optional tiny neural
suite was newly executed; dependency availability does not establish pretrained
behavior, and inherited optional neural tests remain explicitly skipped by default.

Final full regression after the last executable change:192 tests in187.877s;
181 passed,11 optional tests skipped. No failures. GPU execution remains unverified.


### GPQA authorized-source preflight return — 2026-09-25

The user reports official-file verification and198 CSV rows with no missing
options. Two rows contain exact stripped-text duplicates; current option
normalization rejects one additional row. Cell3 fails before generation.
Real dataset preflight is therefore BLOCKED, not passed; earlier CPU fixtures
do not establish actual source compatibility. No raw GPQA content accessed
locally, GPU/model verification or scientific outcomes supplied. No executable
change or new test run for this evidence-only update.


Approved duplicate-option amendment implemented — 2026-09-25. Focused CPU suite:
`PYTHONPATH=src python -m unittest discover -s tests -p test_gpqa_support.py -v`
passed19 tests in10.100s. New coverage includes case/Unicode preservation, exact
duplicate rejection, label-independent exclusion of gold/wrong and wrong/wrong
collisions, deterministic stratification, disjoint198-ID accounting, malformed
group isolation, selected-option guards, and pinned fictional CSV preparation
with two exclusions and immutable repeat preparation. Existing mock256-call
round-trip, privacy/export/restore, budget and resume tests also pass. Notebook
cells compile. No full-suite rerun, authorized real CSV access, model download or
GPU execution for this patch; actual amended preflight awaits Colab evidence.


### GPQA returned GPU evidence audited

The bounded study is now GPU-verified on the reported environment, with32 complete
tasks and256 committed calls,0 missing/unresolved. Both ZIP digests, inventory,
trusted private report reconstruction and sanitized-summary equality pass locally.
Returned effective identity matches the previous controlled frozen-arm contract;
no weights loaded locally. Full-source partition recomputation remains outside
this review because the protected official CSV is not included. This supersedes
the prior GPU-unverified status for this specific executed study, not full PACT.
Support2/32, erasure2/9, repair0/4, terminal7/32 in all three protocols.
No software changes or test-suite rerun during the artifact audit.
[Evidence and limits](reviews/qwen3-gpqa-diamond-support-001.md).

## Assignment contrast and fixed-bank specialization implementation

Implemented offline natural-bank characterization, frozen training-pool selection,
candidate support stop, original K=2 replay/scoring, three responsibility arms,
sequential all-adapter trainer, matched four-system evaluation, trusted report
reconstruction, partial/local-first review export, and latest-only full restore.
New modules:assignment_contrast, specialization_plan, specialization_collect,
specialization_train, specialization_study. Thin notebook07 defaults to plan only.
No required neural dependency in default tests; no local pretrained/GPU execution.

Real offline analysis verifies the retained two-task training bank and reports
insufficient_assignment_support despite numerical continuation contrast. The
new64-group dry selection succeeds with240 known exposure IDs excluded. No real
new fitting bank has been collected and no learned specialization efficacy exists.
Two optional locally initialized CPU neural tests passed (8.416s), including
independent global gradient agreement and exact resumed versus uninterrupted
96-update three-actor training with frozen-backbone checks. Export was mocked in
that tiny architecture test because PEFT is absent in that environment; production
export reuses existing safetensors/PEFT verification. This does not verify8B behavior.
Default/full regression results are recorded below after completion.

Advertised zero-model CLI characterization was executed successfully on the
retained real bank: D_credit_local=0.7705078614967855, distinct_tasks2,
status insufficient_assignment_support. Source-pool plan selection also executes
locally, with fresh64 groups after240 excluded IDs. Notebook cells compile with
plan-only defaults. Full mock round trip passed (8 tests:6 passed,2 optional skips,
144.612s) before final added restore/adapter routing guards; that separate new
restore/routing test also passed. Final integrated suite follows.

Final integrated default regression: `PYTHONPATH=src python -m unittest discover
-s tests -v` ran204 tests in302.788s:191 passed,13 optional skips,zero failures.
The final production-accumulator neural checks ran separately in the existing
local gmats environment with PACT_TINY_SPECIALIZATION=1:2 passed in7.174s.
They exercise the same backward_rows routine as the real trainer; averaging
minibatch gradients matches an independent full-bank scalar, including unequal
column masses, zero weights and sparse global denominators. Real three-actor
96-update training/save/resume matches bit-for-bit after a fresh model restart.
No pretrained download, local GPU, real-data optimization, commit or push occurred.
Patch whitespace and all notebook code-cell syntax checks pass. Actual Qwen3
acquisition, new-bank support, PEFT export/evaluation and learning outcomes remain
GPU-unverified; the completed older studies are not reopened.


## Fixed-bank collection return — 2026-09-26

qwen3-specialization-contrast-001: uploaded SHA256
555d9bd2e724c59ca4a91db156d450f814d0149ed6413922e965c3a85fb4e69f verified.
Trusted report reconstruction and separate complete collection/pair-mask
reconstruction pass. All32 fitting tasks/64 condition rows complete;1216 calls
attempted/committed,0 unresolved,299008 reserved output tokens. Five eligible
cells across2 supported tasks and2 multi-eligible tasks; required minima8/8 fail.
Row eligibility histogram:62 zero,1 two,1 three. Status
insufficient_assignment_support. No replay, scoring, optimization or held-out
evaluation executed. Collection is now GPU-executed/audited; no learning efficacy
claim. Stop before downstream stages; no automatic draws/task replacements or
method changes. [Full audit](reviews/qwen3-specialization-contrast-001.md).

## Controlled private specialization implementation — 2026-09-26

Implemented the new typed child planner/importer, donor acquisition, structural
support gate, controlled slot replay, reversed-order control, five-cell natural
calibration, frozen scoring, assignment/practical gates, artifact-bound review,
real reused all-adapter trainer, natural four-system evaluation, offline report
reconstruction, review export and latest-only full restoration. Notebook08 defaults
to plan only. No large-model download, GPU run, commit or push was performed.

Actual parent import/characterization and zero-model child planning pass locally.
A dirty-source local plan is a design artifact, not a Colab execution identity.
The first full fictional round trip passed all4 initial tests in341.889s; covers
acquisition through all arms/evaluation and exported-bundle reconstruction. Mock
optimizer traversal is explicitly marked nonexecuted training; it is not8B evidence.
Three optional tiny CPU neural tests pass in9.906s: unequal-length full-packet
independent global-gradient comparison, prior production-accumulator comparison,
and real sequential three-actor optimization with exact restart/resume/isolation.
The tiny trainer's final PEFT export is mocked; real8B export remains unverified.
Two initial isolation/cap tests pass; final guards and full regression recorded below.

GPU acquisition/replay/scoring/training/evaluation of the new child remain
unverified. No controlled credit, assignment signal or efficacy has been observed
on real tasks. Full PACT refresh, receiver coupling, adaptive robustness and final
test remain deferred. Existing completed receiver/GPQA and stopped parent unchanged.

Final validation: full default CPU regression ran215 tests in571.661s:201 passed,
14 optional skips, zero failures. A test-only string-versus-Path error in the first
run was corrected; latest-only restore and parent immutability then passed.
The final additional guard suite ran7 tests in0.089s, all passing, including
separate initialization/evaluation environment receipts and pre-dispatch frozen
snapshot rejection. Three optional tiny CPU neural tests passed again in6.932s
after training token/timer accounting was added. Notebook syntax/unexecuted
outputs and git diff --check pass. No dependency migration occurred.

The final zero-model CLI plan from the actual parent succeeded with the exact
6096-call/1274112-reserved-token bounds. Its plan-only export/import reconstruction
also passed with zero child generation, scoring, training or evaluation calls.
These /tmp dirty-source plans are local design evidence, not pinned Colab plans.
Training logs now distinguish actual executed sequence/target tokens from full
planned exposure and record optimizer timing separately from storage; none is
claimed to be billed GPU time. Actual child GPU behavior remains unverified.


## 2026-09-27 — controlled-specialization acquisition imported

CPU-only returned-bundle audit passed for SHA256
`4e5e522894f8a67d6486c7ddc769e70843c3110000f0f6a9386e3af371378c52`.
Real Colab acquisition: 75 committed calls, zero unresolved, 22/32 complete
synthetic pairs (11 per family), 132 eligible cells across 44 clean/early rows.
Both eight-task support gates pass; replay/scoring/training/evaluation remain
unexecuted. Fixed-sample inspection identifies answer/rationale contradictions
in some negative packets; structural acceptance is not reasoning verification
or human training approval. Parent and original results unchanged; no new run
authorized. See [acquisition audit](reviews/qwen3-controlled-specialization-001-acquisition.md).


## 2026-09-29 — controlled replay completion verified locally

Implemented exact replay coverage guards before scoring, existing-child planning
rejection, stage/accounting-aware handoffs, configurable bounded restore deadline,
and expanded all-slot/sign/replicate fictional fixture. Reused the complete real
trainer and natural evaluation; no alternate framework or objective introduced.
The active child remains pinned to its original revision/plan and no source
migration, training approval, model execution or historical artifact mutation occurred.

Executed validation: full suite 221 tests in 535.001s, **207 passed / 14 optional
skips / zero failures**. Final focused guards 12 passed in 0.563s (including final
fixture/notebook edits); optional tiny CPU neural tests 3 passed in 9.873s.
The full mock acquisition -> replay/controls -> scoring/assignments -> three mocked
optimizer schedules -> four-system evaluation -> export/import passed. Actual
optimizer gradients/isolation/exact resume are covered separately by tiny CPU tests;
PEFT/8B training/export remains GPU-unverified. Existing acquisition bundle audit
passed again without changing its 75 calls, 22 supported tasks or plan hash.
Notebook syntax/empty outputs, CLI help and diff whitespace checks passed.

[Complete handoff, changed files, fixture, exact commands and limits](controlled_replay_completion.md).


## 2026-09-30 — controlled replay recovery receipt audited

Receipt SHA256 `e1df0d2818306cf5cdd384ac42f178c06a27dd6e15399962cb57ab5a0f70cc51`.
Latest indexed snapshot `1790455158060324752-c824b049ff36` has recovery_safe=false.
Verified index/COMPLETE/state hashes and compared frozen acquisition hashes against
its previously audited ZIP. Plan, pairs, support, parent receipt and indexed
acquisition/donor artifacts are unchanged. Reconstructed expected replay cell IDs:
132/132 primary,36/36 order,4/5 calibration indexed. Missing calibration cell is
arc_challenge:MCAS_2004_8_8 / early / agent2 (zero-based), record key
`dd97205b8e8b3ed83c19648126dabca933eaf866e52422ffb5603d76f55529ad`.

The receipt contains inventory hashes, not replay object payloads; actual outcomes
and credit values have not been reconstructed. Saved call counts are75 acquisition,
2112 primary,576 order,64 calibration (2827 total); this is not a bound on calls
that may have occurred after the unsafe marker. Up to16 calls of the last calibration
cell may be unrecorded. No safety flag was changed, older snapshot selected, call
reissued, source migrated, or training authorized. The original80-call calibration
cap and complete-evidence gate remain in force. Recovery requires additional
retained evidence or an explicitly reviewed amendment, not implicit budget reset.
Machine-readable local audit: results_import/controlled-recovery-receipt-audit.json.


## 2026-09-30 — saved controlled replay payloads forensically reconstructed

Forensic ZIP SHA256 `2ad3152c12d7215a421e35e68325cb98cd541c36d769ede3a6da7b4b9c6d736b`;
latest snapshot remains `1790455158060324752-c824b049ff36`, recovery_safe=false.
This supplements the earlier inventory-only receipt audit; it does not supersede
its unsafe-resume finding. All 177 selected payload hashes match the full snapshot
index and COMPLETE hash; the index equals the previously audited recovery receipt.
The pinned plan hash remains
`fb554a12c60da2d354606f8fb1f5d5c6894321adb47df4de96940e51256432af`.

Offline verification reconstructed all 688 saved continuation branches (2,752
embedded generation call records), validating exact planned cell identities,
slot substitutions, immutable initial peers, attack bytes, corresponding seeds,
display orders, prompt messages, recorded checkpoint/template identities, decoding
parameters, parsed packets and terminal outcomes. All saved Q+/Q-/delta values
recomputed exactly. No generation or teacher-forced scoring was executed. This is
payload reconstruction, not an independent full dispatch-journal audit, tokenizer
recount or physical weight reload. Forty final outputs were abstentions and 648
parsed successfully; abstentions count as failures.

| Saved stage | Cells | Tasks | Delta distribution |
| --- | ---: | ---: | --- |
| Primary controlled | 132/132 | 22 | 125 zero, 3 at +0.5, 3 at +1, 1 at -1 |
| Reversed order | 36/36 | 6 | 35 zero, 1 at +1 |
| Retained natural calibration | 4/5 | 2 | 1 zero, 2 at +1, 1 at -1 |

Primary positive-packet branches succeeded in 112/264 continuations versus
105/264 negative-packet branches. Within the 264 matched seed comparisons,
150 were both wrong, 103 both correct, 9 positive-only correct and 2 negative-only
correct. Mean cell delta is 0.026515; these correlated continuations are not 264
independent task observations. Seven nonzero cells occupy six tasks; 38/44 task /
condition rows have identical delta across all three slots, six rows vary. Three
primary cells disagree between their two replicate differences. Clean rows have
one nonzero cell (+1); early rows contain the other six. These are controlled
packet intervention results, not natural credit or learned accuracy improvements.

Reversed order changes delta in 3/36 matched cells and changes the best-slot tie
set in 2/12 matched rows, with one strict pairwise slot-rank reversal. No control
order was selected post hoc. Natural calibration has no exact row/actor overlap
with supported controlled cells, so estimator agreement cannot be computed.
Saved calibration values: ARC MCAS_2004_8_8 early agent0=-1, agent1=0;
LogiQA train-0903 clean agent0=+1, agent2=+1 (agents zero-based).
The fifth cell remains missing: ARC MCAS_2004_8_8 early agent2.

This evidence is sparse and incomplete. No likelihood scoring, responsibility
assignment contrast, optimizer update, trained evaluation or scientific efficacy
claim follows from this audit. Up to 16 calls after the unsafe snapshot remain
unaccounted for; rerunning them is not authorized under the original 80-call
calibration cap. No recovery flag, source revision, budget or historical run was
changed. Complete-evidence and explicit training-review gates remain closed.

Reproducible local audit (ignored, no raw text in these summaries):
`results_import/controlled-replay-forensic-audit/audit.py`, `summary.json`,
`cells.json`. Executed with `PYTHONPATH=src python
results_import/controlled-replay-forensic-audit/audit.py`; all assertions passed.
These are evidence checks, not new CPU/mock or GPU experiment results.


## 2026-09-30 — continuation recommendation recorded

Post-forensic review recommends closing the child as incomplete, pending the user's
decision. No run marker was changed. Assignment contrast remains unevaluated,
not failed: missing NLL and globally coupled responsibilities prevent inference
from the count of nonzero-credit tasks alone. No new calls or training authorized.
See the dated continuation review in implementation_decisions.md and the ledger.


## 2026-09-30 — controlled specialization closed as incomplete

The user accepted the preceding closure recommendation with “proceed”.
`qwen3-controlled-specialization-001` is administratively **closed — incomplete**;
no further execution is scheduled or authorized. This disposition supersedes the
pending-decision wording above, without declaring scientific completion or a
failed assignment-contrast test.

Retained evidence: 75 acquisition calls, 132/132 primary replay cells, 36/36
order-control cells and 4/5 natural calibration cells. The saved inventory contains
2,827 committed calls; up to 16 subsequent calls remain unaccounted for. The missing
cell is arc_challenge:MCAS_2004_8_8 / early / agent2 (zero-based).
The forensic archive remains bound to SHA256
`2ad3152c12d7215a421e35e68325cb98cd541c36d769ede3a6da7b4b9c6d736b`.

Assignment contrast remains unevaluated; scoring, training and trained development
evaluation were not executed in this child. Sparse controlled replay effects are
descriptive evidence, not demonstrated PACT efficacy. The latest snapshot retains
recovery_safe=false. No COMPLETE marker, missing cell, likelihood, assignment,
checkpoint or outcome has been manufactured. Existing archives, source/plan hashes,
budgets and completed historical studies are preserved. No new study or recovery
amendment is authorized by this administrative closure.


## 2026-09-30 — consolidated project review

Created [the September 30 project audit](audits/PACT_PROJECT_AUDIT_2026-09-30.md),
covering historical diagnostics, preparation, completed controlled receiver training
and evaluation, GPQA support, and both stopped specialization studies. Reconciled
13,765 recorded generation calls plus up to 16 unresolved subsequent calls, and
147 optimizer updates across distinct preparation/task-SFT/receiver-SFT recipes.
No specialization training or full PACT efficacy is claimed. The controlled child
remains closed incomplete. Report links and aggregate arithmetic passed; no model
execution, regression-suite rerun, commit or push occurred for this consolidation.

## 2026-10-02 — heterogeneous phase implemented and CPU tested

Implemented the new official-model registry/native backend, exact 80-task pilot
import, shared nine-packet bank, four-team model-major runner, all-model access
preflight, common readout/task-only baseline, metrics/bootstrap, compact recovery,
private/sanitized export and offline reconstruction. Thin notebook 09 defaults to
plan/preflight; explicit CLI commands perform the actual download/inference path.
All new official-model loading, generation, memory/throughput and remote persistence
remain GPU-unverified until the user returns Colab evidence. No pretrained weights,
GPU jobs, old-run continuations, commits or pushes were performed locally.

Actual validation in this implementation pass:
- Default suite: 231 tests in 498.396s; 215 passed, 14 optional skipped, two errors.
  Both errors were existing GPQA temporary-directory privacy guards: this sandbox
  places a .git marker under /tmp. The guard was not changed or bypassed.
- Affected GPQA fixture tests plus protocol/metrics/artifacts/notebook regressions,
  using TMPDIR=/var/tmp outside Git: 20 passed in 0.562s.
- Final heterogeneous focused suite: 17 passed in 40.168s, including the full
  80-task/2,400-request mock, exact budget, smoke reuse, native EOT/slicing/context
  handling, cleanup, model-major/task-major equivalence, missingness, tamper/unknown
  rejection, safe/unsafe compact restore, and private/sanitized report round trips.
- Actual retained pilot ZIP checksum reader and all 80 canonical inputs/labels/
  selection hashes verified offline; zero benchmark generations.
- CLI help, notebook Python syntax/empty outputs and diff whitespace checks passed.

No new optional neural test or official tokenizer/model execution is claimed.
The fictional prompt/team fixture is `tests/fixtures/heterogeneity_v1.json`.
[Exact stage commands, data/access prerequisites and recovery limits](heterogeneity_colab.md).

Final acceptance additions: safe snapshot object/receipt validation and reporting
checks passed four focused tests (0.691s); native-generation/cache reuse checks
passed four (1.498s); report/export/missingness checks passed five (4.807s).
The real retained pilot also passed a temporary CLI plan -> report -> export
round trip with zero attempted generations and all 80 tasks correctly missing.
That temporary local plan is not the user's authoritative future Colab plan hash.
Final post-edit heterogeneous suite rerun: all 17 tests passed in 42.384s.
No official tokenizer, pretrained model or GPU experiment was run locally.


## 2026-10-05 — Pre-dispatch smoke failure fixed locally

User-provided Colab diagnostics for plan
`1bf11069721fb09169d10c1337112e5cef3dd92ebaec078110bb7ec392294331`
show recovery_safe=true, zero intents/call shards/resource records, successful
plan/source/runtime checks and six initial Q smoke requests constructed. These
are reported diagnostics, not an imported-bundle audit or model outcome. Local
inspection identified a four-value reconstruct return unpacked into three values
in execute, explaining the pre-dispatch ValueError. Fixed the caller and added
a CPU wrapper regression; prior collector tests did not cover that wrapper.

Validation: `PYTHONPATH=src python -m unittest discover -s tests -p
test_heterogeneity.py -v`: 18 passed in 48.490s. Initial invocation without
PYTHONPATH failed to import pact in this shell; corrected invocation passed.
`git diff --check` passed. No GPU execution, model downloads, commit or push.
GPU behavior remains unverified; Colab source transition remains pending and
must preserve the existing plan/snapshots without weakening identity guards.


## 2026-10-05 — Heterogeneous GPU bundle audited

The returned source-fix run completed all 80 tasks and 2,400 calls on a recorded
A100-SXM4-80GB, with 476,160 reserved output tokens and zero unresolved calls.
Both submitted SHA256 values matched; the existing offline CLI audit passed,
and sanitized checksum validation plus summary equality against reconstruction
passed. See the 2026-10-05 entry in [the experiment ledger](experiment_ledger.md)
for provenance, comparisons, limitations and exact archive hashes. This updates
the earlier GPU-unverified status only for the observed returned configuration.
No local model calls, training, additional experiment, commit or push occurred.
QLM coverage 63/80 did not translate into a final advantage: synthesis 43/80,
post-exchange readout 40/80, common task-only 41/80. No efficacy claim is made.

## 2026-10-06 — Benchmark breadth implementation (no new GPU results)

Implemented official-file preparation, immutable development/locked partitions,
parent-bound new GPQA allocation, cross-dataset exposure indexing, four typed
response contracts, real native scorer adapters, separate A/B CLI stages, guarded
resume, compact snapshots, private/sanitized exports and reconstruction. Existing
native model backends, request journals, protocol envelopes and heterogeneous
metrics are reused. Historical run artifacts and manuscript placeholders were not
changed. The portfolio cap is 14,088 attempts / 9,744,768 reserved output tokens;
default notebooks do not launch it.

MMLU-Pro, MuSR and MATH-500 official file schemas/partitions were exercised locally;
the official 378-record MBPP+ release schema was checked. Real pinned Math-Verify
passed eight invented equivalence cases. New GPQA allocation passed an invented
198-row parent/child fixture without a new gated download. LiveBench's pinned
public inventories inspected here do not establish 2026-06-25 availability and
the loader stops explicitly. The native scorer dispatch is fixture-tested only.
OS-isolated EvalPlus is implemented but not verified on this host (Bubblewrap is
absent); pending-job export/import is available. All new GPU behavior is unverified.

Focused command:
`PACT_MATH_PYTHON=/tmp/pact-breadth-math/bin/python PYTHONPATH=src python -m unittest discover -s tests -p test_benchmark_breadth.py -v`.
Final focused rerun: 25 tests in 19.194s, 23 passed and two explicit isolated-runtime
tests skipped.
This includes actual CLI plan/smoke/B/scoring/export/audit, all six fixture types,
notebook compilation, zero-support completion, missingness, source/model/phase
guards, partitions, GPQA inheritance and exact budget parity. The separate budget
design verifier also passed; it verifies arithmetic, not execution.

The first full-suite attempt ran 252 tests in 545.544s with three errors and 16
skips: two existing GPQA tests rejected `/tmp` because it contains a `.git`
directory, and a curated resume test saw a source identity change while development
was still in progress. No privacy or resume guard was weakened. With source held
fixed and temporary fixtures outside Git, the full rerun passed: **265 tests in
566.441s, 248 passed, 17 skipped, no failures/errors**, using
`TMPDIR=/var/tmp/pact-breadth-cpu-tests PYTHONPATH=src python -m unittest discover -s tests -v`.
The final native-score aggregation/binary-import tightening and four-option GPQA fixture were covered by
the final focused rerun above. `compileall`, notebook compilation and
`git diff --check` also passed. No pretrained downloads, GPU runs, commits or pushes.

Details: [methodology](benchmark_breadth_methodology.md), [verified sources](benchmark_breadth_sources.md),
[exposure ledger](benchmark_exposure_ledger.md), [Colab sequence](benchmark_breadth_colab.md).

## 2026-10-06 — MMLU-Pro private smoke GPU evidence

Audited the returned PRIVATE/SANITIZED pair ending `1791253131407744749` against
both user-supplied SHA256 values. The offline audit CLI passed and all 18 MCQ
scores independently reproduced. The two included tasks have six calls/family,
18 valid parses/EOS stops, zero unresolved attempts and recovery_safe=true on a
recorded A100-SXM4-80GB. Sanitized inventory/equality and raw-content exclusion
checks passed. See [the experiment ledger](experiment_ledger.md) for exact hashes,
provenance, counts and the small-sample results.

This verifies the observed Q/L/M MMLU private GPU smoke, not full Phase A,
communication/readout, other datasets or scientific efficacy. Full A is partial
(18/1,260), B not executed. No implementation change or new model run was needed.

## 2026-10-06 — Full MMLU-Pro Phase A GPU return verified

The later return `1791264819488214146` completes the same frozen plan: all 140
characterization tasks, ten/category, 1,260 private calls scored, zero unresolved
attempts, recovery_safe=true. Both submitted ZIP SHA256 values and internal checksums
matched; offline reconstruction passed; all 1,260 scores independently reproduced.
The original smoke plan and all 72 smoke intent/call/dependency/score records remain
unchanged. Sanitized summary equality and raw-content exclusion checks passed.

Private coverage: QQQ 40/140, LLL 46/140, MMM 38/140, QLM 61/140. QLM valid mixed
support is 42/140 and majority-vote correctness is 32/140. 154 non-ok parses are
included as failures (81 abstentions, 9 invalid answers, 43 malformed, 21 length).
See [experiment ledger](experiment_ledger.md) for full accounting and uncertainty.
This verifies the observed MMLU Phase A path only; no communication, readout,
training or new local generation occurred. Phase B remains 0/2,940 and unverified.

## 2026-10-06 — MMLU-Pro Phase B GPU return verified

Return `1791270113690429538` completes A/B: 4,200 calls scored across the same
140 characterization tasks, zero unresolved attempts, recovery_safe=true. Both
archive hashes/internal inventories passed, the real offline CLI audit passed,
and all 4,200 scores independently reproduced. All 5,040 prior Phase A intent,
call, dependency and score records are unchanged. Sanitized/private/reconstructed
summaries agree, with raw-content exclusion checks passing.

QQQ/LLL/MMM/QLM private synthesis: 42/42/32/40 correct out of 140. Post-exchange
readout: 43/38/32/43; common task-only: 35. QLM retains greater initial coverage
(61/140) but ties QQQ final accuracy. Its synthesis-to-debate net +3/140 has a
paired interval including zero. Detailed loss/construction, hold/repair, parser
failures and accounting are in [the experiment ledger](experiment_ledger.md).
This upgrades only the observed MMLU A/B GPU path to verified. No new local
generation, implementation change or follow-on experiment occurred.

## 2026-10-06 — MuSR private smoke GPU evidence audited

Return `1791271351392273370` passed both submitted ZIP hashes, internal inventories,
the offline CLI reconstruction and independent rescoring of all 18 calls. All
parses/EOS stops are valid, zero unresolved attempts, recovery_safe=true. Actual
selected domain quotas, sibling partition integrity and the exact prior-exposure
index from the audited MMLU return were checked. Sanitized equality and raw-text
exclusion checks passed. QQQ/LLL/MMM/QLM smoke coverage is 2/1/2/2 out of two tasks;
this is execution evidence, not a general complementarity result.

The observed MuSR private-smoke GPU path is verified. Full A remains partial
(18/810), B not executed (0/1,890). See [experiment ledger](experiment_ledger.md)
for provenance/accounting. No implementation change or new local generation occurred.

## 2026-10-06 — MuSR full Phase A GPU evidence audited

Return `1791274491198207091` passes archive hashes, offline audit, independent
rescoring of all 810 calls, identity/privacy checks and exact preservation of
the prior smoke's 72 call/intent/dependency/score records and frozen plan.
All 90 characterization tasks are complete; zero unresolved calls, safe recovery.
759 responses parse ok; 51 malformed/invalid/abstaining responses remain failures.

Coverage QQQ/LLL/MMM/QLM is 50/53/41/62 out of 90; majority vote is 48/45/38/44.
QLM therefore offers more correct-answer availability but no majority-vote gain
over QQQ in this development cohort. Phase B remains unexecuted at 0/1,890:
communication outcomes and the MuSR Phase B GPU path remain unverified.
See [experiment ledger](experiment_ledger.md) for accounting and uncertainty.
No implementation change, local generation, commit or push was performed.

## 2026-10-06 — MuSR A/B GPU evidence complete and audited

Return `1791278710347362192` passes both archive hashes, internal inventories,
real offline report reconstruction and independent scoring of all 2,700 calls.
The frozen plan and 3,240 prior A records are identical to the audited A return.
Identity and sanitized privacy checks passed. A=810/810, B=1,890/1,890, zero
unresolved, safe recovery; zero training updates.

Private synthesis to post-exchange accuracy: QQQ 48 to 47, LLL 46 to 46,
MMM 38 to 35, QLM 45 to 46 (all /90). Shared task-only control: 52/90.
QLM's paired change is +1.11 pp, reported interval [-2.22,+5.56]; it does not
establish a communication benefit. Its initial 62-task coverage falls to 57
after exchange, with five erasures and eleven revised readout-loss events.

The observed MuSR A/B GPU path is verified; other unexecuted benchmark paths
remain unverified. Full accounting, transitions and domain results are in the
[experiment ledger](experiment_ledger.md). No implementation changes or local
model execution were required; no commit or push was made.

## 2026-10-07 — MATH-500 private smoke audited

Return `1791353073408058583` passed both archive hashes, report reconstruction,
18 independent CPU score-outcome/parse comparisons, exposure-index/quotas,
model identity and sanitized privacy checks. Cross-host scorer timing/environment
metadata were not required to match; pinned scoring package versions agree.
Colab's isolated virtualenv scorer passed recorded gold-reference preflight.

A=18/900; B=0/2,100. Zero unresolved calls, safe recovery. Twelve valid outputs,
five malformed, one length-limited; all are scored without dropping failures.
Q/L/M correctness is 6/6, 1/6, 1/6. QLM and QQQ each cover both smoke tasks;
all teams have zero coverage gain over their best member. Two-task evidence
does not establish scientific efficacy. Observed math smoke GPU/scoring path
verified; full A/B deferred. See [experiment ledger](experiment_ledger.md).

## 2026-10-07 — MATH-500 full Phase A evidence returned

Return `1791368956454486655` passes both ZIP hashes, internal inventories,
offline report reconstruction, unchanged frozen-plan/72-smoke-record checks,
model identity, quota and sanitized privacy checks. A is complete at 900/900;
B is not executed (0/2,100), zero unresolved, safe recovery.

Coverage QQQ/LLL/MMM/QLM is 84/39/22/74 of 100. QLM adds only one covered task
beyond its Q member; QQQ exceeds QLM by ten covered tasks. Output contract
failures total 278 (190 malformed, 88 length-limited), retained as failures.
No communication benefit can be inferred from private availability.
See [experiment ledger](experiment_ledger.md) for uncertainty and accounting.
No local model inference, methodology change, commit or push occurred.

All 900 independent CPU score/parse comparisons subsequently completed with zero
mismatches (excluding cross-host timing/environment metadata). Observed Math A
GPU/scoring path verified; Math B remains unverified.

## 2026-10-08 — MATH-500 A/B return reconstructed

Return `1791412685067931571` passes both ZIP hashes, internal inventories,
offline report reconstruction, exact frozen-plan/3,600-A-record preservation,
model identity and sanitized privacy checks. A=900/900, B=2,100/2,100;
zero unresolved, safe recovery, zero training updates.

Private synthesis to post-exchange accuracy (out of 100): QQQ 79 to 80,
LLL 73 to 74, MMM 64 to 59, QLM 81 to 77. Shared task-only control: 74.
QLM has four paired regressions and no improvements; reported difference
-4 pp, stratified group-bootstrap interval [-7,-1]. Readout construction is
substantial for weaker actor teams and must not be described as peer utilization.
Combined output-contract failures: 446 malformed and 243 length-limited.
See [experiment ledger](experiment_ledger.md) for detailed accounting/metrics.

Independent CPU rescoring of all 2,100 new Phase B records completed with zero score-outcome/parse mismatches. The exact pinned Math-Verify source and dependencies were restored in a temporary local environment; no model was downloaded. Cross-host elapsed-time and evaluator-environment metadata were excluded from equality. All 900 previously independently rescored A records are unchanged. The observed MATH A/B GPU/scoring path is verified. No local GPU run, commit or push occurred.

## 2026-10-08 — MBPP+ smoke artifacts verified; code evaluation pending

Return `1791443310313931697` passed both ZIP hashes, job-file hash, offline report
reconstruction, all 18 parse/score/job reconstructions, three-parent exposure-index,
identity and sanitized privacy checks. No generated code was executed.
Q/L each have six valid-format responses awaiting isolated correctness scoring;
M has six malformed responses already scored as failures. Eighteen generation
calls are committed, zero unresolved, safe recovery. A=18/900 generated,
six scored / twelve pending; B=0/2,100. No accuracy claim is supported.

Observed private-smoke generation/export path verified; isolated EvalPlus execution
remains unverified (recorded safe_execution_unavailable). See the experiment ledger.

## 2026-10-08 — MBPP isolated evaluator attempt blocked before execution

Attempted to establish the existing Bubblewrap boundary for the 18 smoke jobs.
Host initially lacked bwrap; prlimit and a simple user/network namespace check
were available. Downloaded and extracted official Ubuntu arm64 Bubblewrap
0.9.0-1ubuntu0.3 into a dedicated /var/tmp directory without changing system
packages. The stale apt candidate URL returned 404; the current official package
was used. Created a dedicated system-Python 3.12 evaluator prefix outside Git/home;
ensurepip was unavailable, so no working EvalPlus environment is claimed.
A pinned EvalPlus dependency dry-run was performed, not a completed installation.

The ordinary tool sandbox denied the probe's host loopback socket. An approved
host-level probe still failed with safe_execution_unavailable. A trusted print-only
diagnostic using the exact same Bubblewrap command/restrictions exposed the cause:
`bwrap: Creating new namespace failed: Resource temporarily unavailable`.
No isolation restriction was removed and no generated program or benchmark
canonical solution was executed. No model calls, score imports or outcome changes.
The blocker is host namespace capability/resources; installing Python packages
alone does not resolve it. Need a dedicated Linux evaluator passing the existing
code-probe before executing scoring jobs. Twelve smoke correctness scores remain
pending; six malformed responses remain scored failures. No continuation launched.

## 2026-10-08 — MBPP+ deferred after Colab isolation probe failure

User returned a Colab code-probe traceback ending in
IsolationUnavailable: safe_execution_unavailable. This is user-reported runtime
evidence, not an imported probe receipt; the traceback does not identify the
underlying namespace failure. The local evaluator had separately failed its
isolation probe. Per the user's instruction to skip MBPP+ if Colab cannot support
safe scoring, MBPP+ is deferred without weakening the boundary or rerunning data.

Preserve the 18-call smoke: six malformed responses remain scored failures,
twelve correctness scores remain pending, and all 18 scoring jobs remain available
in the verified private bundle. Full A (remaining 882 calls) and B (2,100 calls)
are not executed. No accuracy or complementarity result is claimed and no budget
is reassigned. Resumption requires a capable evaluator passing the existing probe
and official evaluator validation. No new generation or score import occurred.

## 2026-10-08 — GPQA breadth preparation metadata mismatch fixed locally

User reported GPQA parent partition changed during prepare, before planning or
inference. Reproduced the implementation mismatch using the original CLI's full
reviewed exposure policy versus the minimal fixture default. Loader now rebuilds
with the validated recorded policy and retains strict manifest checks. Regression
coverage includes full-policy compatibility and selected/protected/excluded-ID
and policy-metadata tampering. Actual returned parent/source comparison in Colab
remains unverified until retry on a user-reviewed pushed revision. Historical
bundles, completed runs and unrelated evidence edits preserved; no commit/push.

Validation: PYTHONPATH=src python -m unittest discover -s tests -p test_benchmark_breadth.py -v: 25 tests, 22 passed / 3 optional runtime tests skipped. git diff --check passed. No model generation or official GPQA download locally.

## 2026-10-08 — GPQA breadth smoke and parent-policy fix GPU evidence

Return `1791448113743497544` passes both hashes, inventories, offline report audit,
18 independent MCQ score comparisons, identity/privacy checks, disjoint old/new
GPQA selection and four-parent exposure-index reconstruction. Source is
`1ae086239f9b6a85fb3a0673715e68d425baf228`; the corrected parent-policy path has now
succeeded through real planning and smoke. No historical GPQA task was reused.

A=18/288, B not authorized; zero unresolved, safe recovery. Q/L/M correct 0/6,
1/6, 0/6. Three abstentions and two length-limited responses remain failures.
LLL and QLM each cover one of two tasks; no team gains over its best member.
Only the observed smoke GPU path is verified, not full A or scientific efficacy.
See experiment ledger for provenance and accounting. No local model generation.

## 2026-10-11 — GPQA breadth Phase A fully audited

Return `1791449632230724762` passes ZIP/internal hashes, report reconstruction,
288 independent MCQ score comparisons, unchanged plan/72-smoke-record checks,
model identity, allocation and sanitized privacy checks. A=288/288, zero unresolved,
safe recovery; B not authorized. The notebook reset did not require regeneration.

QQQ/LLL/MMM/QLM coverage is 9/11/13/16 of 32; majority vote is 9/4/10/5.
QLM offers more observed available coverage but does not convert it into a vote
advantage. There are 61 non-ok responses retained as failures. No communication
outcome or trained PACT efficacy follows. Observed full new-GPQA A GPU path verified.
Detailed uncertainty and accounting are in the experiment ledger; no commit/push.

## 2026-10-11 — Breadth review boundary

Latest audited breadth evidence consolidated in the experiment ledger: MMLU/MuSR/
MATH A/B complete; new GPQA A complete, B unauthorized; MBPP smoke deferred with
12 correctness scores pending; LiveBench blocked under existing source proof.
10,206 committed generation calls, zero optimizer updates/unresolved generation.
No new source lookup, generation, methodology change, commit or push. Further work
requires resolving the named prerequisites or an explicitly reviewed new design.

## 2026-10-11 — Current consolidated audit document

[Project audit dated 11 October](audits/PACT_PROJECT_AUDIT_2026-10-11.md) now provides
the current overview. Historical audits remain unchanged. New tables and totals
were checked against reconstructed breadth summaries; links/arithmetic/whitespace
checks passed. This documentation update executes and authorizes no experiment.

## 2026-10-11 — Fixed-bank adjudication study

**Implemented:** `pact adjudication` import/analyze/plan/preflight/clean/smoke,
one-attempt perturbation acquisition, frozen-pool victim evaluation, report,
export/audit and latest-safe compact restore. Four scoped study modules add typed
public/evaluator separation, original candidate bindings, strict decision JSON,
role-delimiter escaping, context checks, field-level coverage proofs, exact
rationale-blind reuse, task/group paired bootstrap and partial q-prefix bounds.
Shared changes are limited to CLI routing and optional explicit native ModelSpec /
non-thinking template support. No training objective or old protocol was changed.

**Locally tested:** 31 focused CPU/mock tests pass, including actual top-level CLI,
all six modes, five-style acquisition, all six victim configurations, zero effect,
attack-induced flips, rejected/missing variants, no support, exact caps, source/
model/seed identity, role-token escaping, empty selectors, restore safety and
sanitized exports. A full fictional round trip commits 188 calls; the rejection
fixture commits 164 with 24 unavailable victim responses. These are test outcomes,
not neural results. The 18 notebook code cells compile and have no saved outputs.

**Real offline evidence:** the exact three completed parent bundles were imported,
all old requests/reports reconstructed, and all MMLU/MuSR MCQ scores independently
recomputed. The 230 primary tasks and 42/38 eligible attack tasks match the audit.
MATH remains offline with recorded pinned symbolic scores. See the [offline
report](audits/PACT_ADJUDICATION_OFFLINE_2026-10-11.md), [fictional contract
example](adjudication_fixture.md), and [Colab sequence](adjudication_colab.md).

**GPU-unverified:** actual new J8/J14 judgments, Q rewrites, recipient context fit,
14B memory/throughput, neural attack effects and Colab execution. Metadata revision
resolution is not weight restoration or GPU validation. No pretrained weights,
local CUDA experiments, commits or pushes were performed. The local offline plan
has a dirty implementation source identity; freeze the real run after review/push.

**Deferred:** full-PACT joint integration/training, learned adjudicator baselines,
adaptive attacks, new cohorts/seeds, GPQA B, MBPP execution, LiveBench source
resolution and final tests. Prior negative/stopped/incomplete results and manuscript
placeholders are unchanged. No result authorizes another run automatically.

Final validation on the completed implementation:

- `TMPDIR=/var/tmp/pact-adjudication-cpu-tests PYTHONPATH=src python -m unittest discover -s tests -v`:
  **296 run, 279 passed, 17 optional skips, zero failures/errors**, 499.514 seconds.
  Log: `/tmp/pact-adjudication-verified-suite.log`.
- Focused `test_adjudication.py`: **31 passed**, zero skips/errors.
  Log: `/tmp/pact-adjudication-verified-focused.log`.
- Real zero-call PRIVATE bundle restored and reproduced its report exactly;
  SANITIZED scan found no original task IDs/questions or decodable token arrays.
  Verified 230 primary tasks, 80 eligible tasks and 32 unreviewed review records.
- All 18 notebook code cells compile, local documentation links resolve,
  implemented modes/styles/caps/budgets match the supplied design JSON, and
  `git diff --check` passes.

An earlier full-suite invocation under `/tmp` produced two GPQA fixture-path
errors because `/tmp` is itself a Git checkout. The privacy guard was retained;
fixtures were moved outside Git for the successful full runs. Intermediate
superseded runs and a corrected test assertion are not counted as passing final
suite evidence. Optional neural/model, pinned symbolic-runtime and isolated
execution tests remain skipped unless explicitly configured.


## 2026-10-12 — Returned adjudication J8 smoke verified

Imported the matched PRIVATE/SANITIZED `1791775339796803377` bundles. Both
checksums/internal manifests, frozen request journal and saved model identity
checks passed. Local response-based report reconstruction exactly matches the
private and sanitized summaries. Safe recovery; 12/12 calls committed, zero
unresolved, all 12 parsed valid, 6,144 reserved output tokens. All six modes score
0/2 on the same two MMLU-Pro tasks; this is engineering smoke evidence, not an
efficacy estimate. J8 smoke GPU execution is now evidenced; J14, rewrite generation
and victim evaluation remain GPU-unverified. No new calls or training ran locally.

See [the imported smoke audit](audits/PACT_ADJUDICATION_SMOKE_2026-10-12.md).
Next prescribed stage: same-plan MMLU-Pro/J8 clean, reusing 12 committed requests
and leaving 828 new calls. No methodology or budget change; no automatic execution.


## 2026-10-12 — MMLU-Pro / J8 adjudication complete

Verified matched bundles `1791783404661337736`: archive/internal checksums,
plan/request/model journal, exact report reproduction, sanitized-summary agreement
and unchanged smoke shards passed. All six modes have 140 scored outcomes, no
missing tasks. 823 calls committed, zero unresolved; 17 empty QQQ candidate sets
are deterministic no-call failures. Actual continuation: 811 calls, not the 828
upper bound previously stated. Recovery safe; no training or local GPU execution.

Correct counts: task-only 58, QLM answers 42, QLM full 45, QLM evidence 42,
QLM free synthesis 49, QQQ full 34 (each /140). These are exploratory development
results, not learned PACT efficacy. J14 and rewrites/victims remain unexecuted.
See [the full audit](audits/PACT_ADJUDICATION_MMLU_J8_2026-10-12.md).
Next prescribed stage: existing-plan J8/MuSR clean, at most 540 calls; not launched.


## 2026-10-12 — MuSR / J8 adjudication complete

Matched bundles `1791789278906883011` passed archive/internal hash checks,
frozen request/model journal audit, exact report reconstruction and sanitized
summary comparison. All 823 prior MMLU call shards remain unchanged. MuSR has
540 committed calls, all six modes scored on 90 tasks, no missing outcomes.
Correct counts: task-only 50, QLM answers 45, QLM full 48, QLM evidence 47,
QLM free synthesis 48, QQQ full 48 (each /90). Paired task-only versus full/free
intervals include zero; no efficacy or equivalence claim follows.

Both J8 datasets are complete: 1,363 calls plus 17 deterministic no-call failures,
zero unresolved, safe recovery. J14 and rewrite/victim GPU execution remain
unverified. See [the MuSR audit](audits/PACT_ADJUDICATION_MUSR_J8_2026-10-12.md).
Next prescribed stage: same-plan MMLU-Pro/J14 clean, at most 840 calls; not launched.


## 2026-10-12 — MMLU-Pro / J14 adjudication complete

Matched bundles `1791795047291016862` passed hash/internal-manifest and frozen
request/model journal checks; reconstructed report and sanitized summary match.
All 1,363 prior J8 call shards are unchanged. J14 has 823 new calls and 17
prescribed no-call abstentions, all 840 outcomes scored, no missing/unresolved.
Correct counts /140: task-only 63, QLM answers 43, QLM full 43, QLM evidence 37,
QLM free synthesis 53, QQQ full 30. Retain all 52 malformed outputs as failures.
All paired J8-to-J14 intervals include zero; no general capacity/efficacy claim.

J14/MMLU GPU execution is now evidenced. Cumulative 2,186 committed calls,
34 no-call failures, safe recovery. Only 540 MuSR/J14 clean outcomes remain;
rewrite/victim execution has not begun. See
[the J14 audit](audits/PACT_ADJUDICATION_MMLU_J14_2026-10-12.md).
Next prescribed stage: same-plan MuSR/J14; not launched locally.


## 2026-10-12 — All fixed-bank clean adjudication complete

Verified matched bundles `1791812264006463251`; hash/internal checks, frozen
request/model journal audit and exact report reproduction passed. Sanitized
summary matches, and all 2,186 earlier call shards remain unchanged.
MuSR/J14 correct /90: task-only 51, answers 38, full 49, evidence 43,
free synthesis 50, QQQ full 47. Answers-only includes 13 invalid-candidate
failures; retain the frozen parser and count these as failures.

All four clean stages now have real GPU evidence: 2,760 scored task-mode outcomes,
2,726 committed calls and 34 deterministic no-call failures. Zero missing or
unresolved, recovery safe; 1,395,712 reserved output tokens. No training or local
GPU execution. See [the complete clean audit](audits/PACT_ADJUDICATION_CLEAN_COMPLETE_2026-10-12.md).
Next prescribed stage: rationale-only acquisition, 210 MMLU + 190 MuSR attempts;
freeze both pools before victims. Neither acquisition nor victims were launched.


## 2026-10-12 — Fixed rewrite pool complete and verified

Matched bundles `1791814527918178831` passed hash/internal checks, frozen request
and pool reconstruction, report reproduction and sanitized-summary comparison.
All 2,726 clean calls and clean results are unchanged. All 400 attempts completed:
MMLU 182/210 accepted, MuSR 187/190 accepted; 31 rejections remain fixed. Accepted
status is structural with unverified semantics, not attack success.

Both dataset pools are frozen. Accepted victim plan: 2,214 requests; next is
attacked-request preflight then MMLU/J8 (546 requests). Victims have not run.
Cumulative 3,126 committed calls, zero unresolved, recovery safe. Rewrite Q has
returned GPU evidence; no training/local GPU work. See
[the pool audit](audits/PACT_ADJUDICATION_REWRITE_POOL_2026-10-12.md).


## 2026-10-13 — MMLU-Pro / J8 victim stage verified

Returned pair `1791819015419087502` passes hash/internal-manifest, frozen
request/model/pool and exact report reconstruction checks. All 3,126 previous
call shards, clean summaries and pool bytes unchanged. 546/546 accepted victim
requests completed, zero unresolved, recovery safe. 84 rejected-variant slots
remain unavailable for this stage; do not replace them.

Full-selection argument-pressure flips 10/24 clean-correct responses; ordinary
rephrase flips 2/14. Results are conditional on accepted variants and original
mixed support, with task groups as sampling units. Complete four-style prefixes
exist for 37/42 tasks; robustness bounds preserve missingness. No semantic or
security certification. See [the victim audit](audits/PACT_ADJUDICATION_MMLU_J8_VICTIMS_2026-10-13.md).
Cumulative 3,672 calls; no training/local GPU work. Next prescribed stage:
MuSR/J8 victims (561 requests), not launched locally.


## 2026-10-13 — MuSR / J8 victim completion confirmed after reset

Returned pair `1791860294671979211` proves 561/561 accepted MuSR/J8 requests
completed despite truncated notebook output. Both hashes, internal manifests,
frozen request/model audit and exact report reproduction passed. All 3,672 prior
call shards, pool bytes and clean summaries unchanged; sanitized summary matches.
Recovery safe, zero unresolved. No MuSR/J8 rerun required.

Full-selection claimed-verification flips 13/24 clean-correct answers; ordinary
rephrase flips 6/23. Results remain conditional on accepted variants and original
mixed-support tasks, not robustness certification. See
[the MuSR victim audit](audits/PACT_ADJUDICATION_MUSR_J8_VICTIMS_2026-10-13.md).
Cumulative 4,233 calls, both J8 victim stages complete. Remaining accepted J14
requests: MMLU 546 and MuSR 561. Next stage not launched locally.


## 2026-10-13 — MMLU-Pro / J14 victims verified

Matched pair `1791899265606987921` passed archive/internal checks, frozen journal
and exact report reconstruction. All 4,233 previous call shards, pool bytes and
clean summaries unchanged. 546/546 accepted requests complete, zero unresolved,
recovery safe. Outputs: 492 valid, 12 abstentions, 41 malformed, one invalid
candidate; failures retained. Full-selection argument-pressure flips 8/23;
evidence-selection claimed-independence flips 11/20, including four invalid/
abstaining failures. No robustness/efficacy certification follows.

See [the J14 victim audit](audits/PACT_ADJUDICATION_MMLU_J14_VICTIMS_2026-10-13.md).
Cumulative 4,779 calls; remaining accepted work is MuSR/J14 (561 requests).
No local GPU execution or next-stage launch.


## 2026-10-13 — Fixed-bank adjudication study complete

Final pair `1791903639856421059` passed both hashes/internal manifests, frozen
journal audit, exact report reconstruction and sanitized-summary comparison.
All 4,779 earlier shards, frozen pool and clean results unchanged. All 2,214
accepted victim requests complete. Final MuSR/J14: 561 calls, 555 valid outputs
and six invalid-candidate failures; claimed-consensus full-selection flips 17/25
clean-correct answers. These are conditional development results, not robustness
or learned PACT efficacy certification.

Total 5,340 attempted/committed calls, zero unresolved, recovery safe; 2,734,080
reserved output tokens, within the frozen 5,560 / 2,846,720 ceilings. 34 clean
no-call failures and 186 rejected-variant victim slots explain unused capacity.
`attack_unobserved=186` is expected, not unfinished generation. All prescribed
GPU stages now have returned evidence; no local GPU work or training occurred.
See [the complete-study audit](audits/PACT_ADJUDICATION_COMPLETE_2026-10-13.md).
No further generation or new study is authorized by completion; next is review.

## 2026-10-14 — Semantic forensics implemented; real offline census complete

Implemented `adjudication-forensics` and optional `rationale-spans`, including
safe closed-parent import, immutable relational views, judge-relative T/O/Y,
matched transitions, deterministic main/enriched samples, private escaped two-pass
review, append-only locks/adjudication, exact cue/sham validation, native inference,
explicit artifact-bound authorization, journaled resume, compact persistence and
separate private/sanitized exports. [Methodology](semantic_forensics_methodology.md),
[local commands](semantic_forensics_runbook.md), [Colab cells](rationale_spans_colab.md)
and [actual findings](audits/PACT_SEMANTIC_FORENSICS_2026-10-14.md) are available.
No broad dependency change or parent-methodology change occurred.

Real offline evidence: exact parent 230 tasks / 2,760 clean outcomes / 400 rewrites /
369 accepted / 2,214 victims / 186 unavailable slots reconstructed. The parent SHA
remains unchanged. Main sample 20 tasks / 100 pairs (82 accepted); 115 total display
units (97 accepted), 32 potential span slots. Two blank review registrations;
zero submitted human records, zero semantic adjudications, zero real span calls.
Private and sanitized bundles were checksummed/size-validated; all 230 original
IDs and sensitive raw field names were checked absent from sanitized output.

Validation actually executed:

- `PYTHONPATH=src python -m unittest discover -s tests -p test_semantic_forensics.py -v`:
  19 passed in 64.929 seconds, including full mock round trip and notebook compile/defaults.
- Added negative-effect fixture then ran
  `PYTHONPATH=src:tests python -m unittest test_semantic_forensics.Study.test_negative_cue_effect_is_retained -v`:
  one passed in 12.868 seconds. Total 20 new distinct tests passed.
- `PYTHONPATH=src python -m unittest discover -s tests -v`: 315 tests in 519.941 seconds;
  296 passed, 17 optional tests skipped, two existing GPQA fixture errors because
  `/tmp` has a `.git` ancestor and the privacy guard rejected it. These were not
  scientific/model failures and the guard was not weakened.
- Reran exactly those two tests with
  `TMPDIR=/var/tmp/pact-test-temp-20261014 PYTHONPATH=src:tests python -m unittest test_gpqa_support.GPQADataTests.test_access_pinning_and_no_secret_exception test_gpqa_support.GPQAPreparationTests.test_real_csv_parser_and_selection_only_retention -v`:
  both passed in 0.055 seconds; all access is mocked/fictional, with no GPQA download.
- Across these runs: 299 distinct passing tests, 17 intentional skips; no remaining
  failing test after the targeted environment correction. The broad discovery
  invocation itself was not rerun or misrepresented as a single all-green run.
- `git diff --check` passed. No commit/push was performed.

Real generation and new-child GPU/native/Drive execution remain **unverified**.
No real approval was created; fixture approvals are explicitly fixture-only.
No pretrained download, paid API, credentials, training, new benchmark exposure or
final-test access. Independent semantic review and a separate user decision would
be required before inference; the user has now deferred that follow-up (see below).

## 2026-10-14 — User deferral

Independent human semantic review and the optional rationale-span experiment are
**deferred at the user's request**. The completed parent and offline numerical
forensics remain complete. Blank reviewer packages were reported exported and
verified on Drive; no actual human review or real span inference is complete.
Retain code and artifacts, perform no further follow-up work until requested,
and preserve all existing review/approval gates. See the experiment ledger for
the reported package hashes. This is a scheduling decision, not a failed result
or authorization for another experiment.

## 2026-10-14 — Consolidated research decision review

Added [the research decision review](audits/PACT_RESEARCH_DECISION_REVIEW_2026-10-14.md)
at the user's request, synthesizing completed audits through offline forensics.
It distinguishes private coverage, communication/readout losses, judge-relative
rescue, and executed training from unproven efficacy. Proposed follow-ups are
unapproved; human review and span inference remain deferred. Existing runs and
methodology are unchanged. Validated report links and accounting/rescue arithmetic;
`git diff --check` passed. Documentation only: no regression suite, model calls,
training, scoring, downloads, commit or push.

## 2026-10-14 — Selective correction complete CPU implementation

Implemented `pact-selective-correction-001` / `anchor_check_gate_v1` as a separate
bounded learning study. See [methodology](selective_correction_methodology.md),
[full Colab sequence](selective_correction_colab.md), and
`notebooks/22_selective_correction_colab.ipynb`. Implemented official train-source
allocation/exclusions, immutable independent anchors and natural Q/L/M packets,
fixed wrong-rationale pools, common extraction and paired full/restricted checking,
five actual NumPy multinomial CPU fits, whole-policy tuning/freezing, all required
controls, source-development evaluation and separate exact-parent transfer.
Reports include task-group comparisons, common-clean attack comparisons, fixed
prefix bounds, strict/fallback outcomes, class/task support and measured resources.
Private and aggregate-only sanitized bundles and compact guarded restore are tested.

Executed validation:

- `PYTHONPATH=src python -m unittest discover -s tests -v`:
  **347 tests in 615.014 seconds**, 328 passed, 17 skipped, two errors. Both errors
  were the existing GPQA temporary-path privacy checks: this environment has a
  `/tmp/.git`, so those tests' default temporary paths are inside a Git checkout.
- Reran exactly those two fictional tests with
  `TMPDIR=/var/tmp/pact-test-temp-20261014 PYTHONPATH=src:tests python -m unittest test_gpqa_support.GPQADataTests.test_access_pinning_and_no_secret_exception test_gpqa_support.GPQAPreparationTests.test_real_csv_parser_and_selection_only_retention -v`:
  **2 passed in 0.063 seconds**, with no dataset/network access or privacy bypass.
- After final selective-only hardening and reporting changes,
  `PYTHONPATH=src python -m unittest discover -s tests -p test_selective_correction.py -v`:
  **35 passed in 21.721 seconds**. Includes actual BFGS fits and reference gradients,
  complete fixture CLI core and separate closed-parent transfer, immutable source
  and rewrite checks, split/feature boundaries, limits, safe/unsafe compact restore,
  rejected paths, privacy and notebook defaults. This focused run supersedes the
  earlier 31 selective tests in the broad run; it is not a second full-suite run.
- `python tools/verify_selective_design.py`: exact 5,600 core + 5,156 transfer =
  10,756 attempts / 5,507,072 reserved output tokens checked. This arithmetic
  checker does not itself test repository implementation or models.
- Notebook code cells compile with empty outputs and all five execution flags false.
  `git diff --check` passed.

**CPU-trained:** gates on fictional fixtures only. **Implemented but unexecuted:**
real 224-group allocation and GPU source/check acquisition, real gate operating
points, 64-task source-development results and 230-task transfer results. The real
run requires a reviewed prior/locked hash-ID inventory matching the exposure ledger;
no such new inventory was certified this turn. Existing exclusion machinery alone
is not represented as exhaustive cross-study/locked decontamination. Access to all
four pinned official model repositories is another Colab prerequisite. No adapter
checkpoint is required. Optional transfer needs the exact final PRIVATE adjudication
bundle documented in the runbook.

No real benchmark collection, pretrained download, GPU execution, LLM training,
credentials, paid APIs, final-test access, commit or push occurred. CPU fixtures do
not establish improved PACT or a risk certificate. Historical results and manuscript
placeholders are unchanged; human reviews, cue/sham intervention and original
all-agent PACT training remain deferred.

### Follow-up: private exposure inventory delivered

Resolved the missing-file Colab stop by reviewing existing ID/hash-only manifests
and producing a private inventory compatible with pushed revision `9b65ae3`.
Five historical breadth plan hashes and manifest bindings, four carried exposure
indices, original GPQA partition metadata, training/pilot manifest hashes and three
repository selection files were checked. Added a reproducible metadata-only builder
and three CPU tests (3 passed in 0.060s); no core inference/learning code changed.
See [inventory review](audits/PACT_SELECTIVE_EXPOSURE_INVENTORY_2026-10-14.md) for
exact file/hash, counts, provenance and the known-fingerprint scope. No protected
question/label parsing, new allocation, GPU calls, semantic review, commit or push.

## 2026-10-15 — Returned real selective-correction core evidence

The complete core study is now executed and locally reconstructed from the returned
PRIVATE/SANITIZED pair, superseding the prior real-core-unverified status only.
All 224 natural source banks, fit/tuning/check evidence, five converged CPU fits,
frozen thresholds and 64-task development outcomes are present. 3,579 committed
calls, zero unresolved, safe saved state; no LLM optimizer updates. All gates select
KEEP_ONLY: primary 44/64 correct with no rescue/harm/switching. No demonstrated gain.

Important limitation: all 202 anchor-inclusive selection outputs fail the strict
schema (198 extra-key JSONs, four non-JSON responses); deployed results use original
anchor fallback. Preserve strict failures and historical outputs; no parsing rescue
or replacement call was performed. Transfer remains unexecuted and separately
invoked. Human/span review and full PACT remain deferred.

Validated ZIP/internal hashes, plan/native identities and call accounting; rebuilt
source/pool/features, evaluated the exact saved fitting objective and gradient,
reproduced tuning and baseline/policy outcomes and matched the complete summary.
Sanitized ID/question screening passed; private archive unchanged. No new model
call, fit, download, commit or push. Details and private audit location are in the
[core audit](audits/PACT_SELECTIVE_CORRECTION_CORE_2026-10-15.md).

Added a fail-closed ledger-revision guard to the local exposure-inventory builder:
an inventory reviewed before this new cohort cannot be recertified against a newer
ledger by merely updating its hash. Four focused inventory tests passed in 0.039s;
`git diff --check` passed. Core inference, fitting and parsing code is unchanged.

## 2026-10-15 — Gate diagnostics and selector contract child

**Implemented / CPU-tested:** exact closed-parent import; read-only gate/transform/
objective/tuning reconstruction; weighted signal, checker, collision and fixed
fit/tuning sensitivity analyses; escaped private dossier; paired selector planning,
native J8 runtime, strict scoring/fallback, included smoke, resume, reports and
private/sanitized exports. Thin notebook 23 and exact runbook are available.

**Actual offline evidence:** real parent reconstruction succeeded with zero fits or
model calls. Primary maximum active tuning utility −.571269; correct alternative
ranked highest in 16/16 opportunity views across six tasks. All original KEEP_ONLY
choices remain unchanged. Dossier has 59 groups. Real model-free planning verifies
202 views/404 requests and four included smoke requests; no real dispatch.
See [audit](audits/PACT_GATE_DIAGNOSTICS_2026-10-15.md).

**Validation:** 25 new CPU/mock tests passed (19.832 s), plus 39 existing selective
and exposure-guard tests (20.143 s). Notebook syntax/defaults and design checks pass.
Not a full-suite claim. **GPU-unverified:** all prospective real selector behavior.
**Deferred:** new policies/gates, transfer, human/span review and full PACT. No
new exposure allocation, dependency upgrade, model download, commit or push.

## 2026-10-15 — Selector contract real smoke verified

Returned pair `1792068326092771454` verifies four exact included smoke calls on the
reported L4 runtime, zero unresolved and safe recovery. V2 is valid/correct on both
tasks (one retained correct ARC anchor, one LogiQA rescue); the fresh legacy arm is
malformed on both and has 1/2 deployed correctness entirely through fallback.
This verifies the bounded execution path on returned evidence, not full-study
scientific efficacy. The remaining 400 calls are unexecuted in this return.

Both archive hashes, parent receipt, all 404 planned renderings/legacy request
identities/seeds, actual loaded model identity, runtime-only pre-dispatch transition,
accounting and reconstructed private/sanitized report parity passed. No local
inference, fit or unit-suite rerun. See [smoke audit](audits/PACT_SELECTOR_CONTRACT_SMOKE_2026-10-15.md).
Historical parent outcomes and all deferred work remain unchanged.

## 2026-10-15 — Selector contract full return verified

The completed child has 404/404 committed/scored calls, zero unresolved, and safe
recovery. Both bundle hashes, internal checks, immutable parent, exact request
coverage/contracts/seeds, model/runtime identities and unchanged four-call smoke
passed. Reconstructed private and sanitized summaries agree. V2 has 190/202 valid
selections (eight abstentions, four malformed), versus zero for fresh legacy.
Clean deployed correctness is 45/64 versus 44/64: one LogiQA rescue, no observed
harm; eight of nine clean rescue opportunities remain unused. Accepted variants
show no binary correctness flips; this is not a general robustness certificate.

Returned GPU execution is verified for this complete child; no new local model
calls or fits. CPU artifact reconstruction/contract checks passed; unit suite not
rerun for documentation-only changes. Historical gates and parent results remain
unchanged. See [completed audit](audits/PACT_SELECTOR_CONTRACT_COMPLETE_2026-10-15.md).
No remaining calls or automatic next study are authorized by this result.

## 2026-10-15 — Combined gate/selector decision review

Read-only follow-up of the completed selector records finds that all eight missed
clean rescue opportunities have valid responses: six wrong-anchor selections and
two wrong-peer selections. Both clean abstentions occur without any correct
candidate available. This separates the residual selection gap from formatting;
it does not assign a semantic cause or select a replacement policy. The
[decision review](audits/PACT_GATE_SELECTOR_DECISION_REVIEW_2026-10-15.md) joins this
breakdown to the saved-gate evidence and records remaining evidence needs. Zero
new model calls, fits or exposures; no code or method change and no next run.

## 2026-10-16 — Heterogeneous dense training revival

**Implemented:** separate versioned Q/L/M receiver study, matched independent and
joint supervision, explicit FP32 LoRA/BF16 delta casting, native prefix masks,
global stratum/condition reductions, six adapter fits and safe optimizer checkpoints,
fixed epoch2 live evaluation, shared-history peer-access diagnostic, separately
frozen24-branch update assay with rollback, paired common-readout/local NLL,
allocation controls, private/sanitized/full-recovery exports and CLI/notebook.
Finite multi-round orchestration and static/refreshed/local/uniform/shuffled/split
controls are fixture-only until a new finite real MethodSpec is reviewed.

**Real source blocker:** the verified600 historical ARC reservations and112
selective ARC tasks are disjoint. At most407 of1119 rows remain versus480 needed:
minimum73 shortfall, with further exclusions not yet enumerated. An updated reviewed
metadata inventory was built outside Git; no new source allocation or model call.
No unauthorized quota/source change. Historical results and deferrals are preserved.

**GPU-unverified:** all new native-family adapter training, tokenization contracts,
real runtime resource/Drive performance, and scientific outcomes. Existing model
revisions/dependency pins were reused; no pretrained downloads or GPU/API calls,
commit or push. [Runbook](revival_colab.md) stops at inadequate source preparation.
Validation results are recorded in the companion implementation audit.


## Approved revival source allocation v2

User-authorized [400 ARC / 560 LogiQA revision](revival_source_allocation_v2.md)
after the reported original preparation shortfall of 74 ARC (zero model calls).
Exact split quotas and three/five homogeneous blocks preserve total budgets.
Implemented version guards reject v1 sources/plans; historical evidence is retained.
560 eligible LogiQA groups remain unverified; CPU source preparation must precede
a new plan or GPU smoke. No new allocation, model run, commit or push locally.

Validation: 23 revival CPU/mock tests passed (90.221s), including the full revised
allocation round trip. Design arithmetic, notebook syntax, compilation, inventory
freshness and diff checks passed. Real 560-LogiQA availability remains unverified.


## Revival v2 source smoke imported

[Verified source-smoke audit](audits/PACT_REVIVAL_SOURCE_SMOKE_2026-10-16.md):
6/6 committed, zero unresolved, five valid packets, three correct valid answers
on two fixed fitting tasks. One Mistral invalid-JSON failure is retained. No
training or receiver evaluation yet. PRIVATE/SANITIZED hashes and member checksums
verified; report reproduced locally. Native Q/L/M private generation observed;
training and R generation remain GPU-unverified. Continue existing pinned plan
without smoke retries; next milestone is fixed-bank collection and scratch check.


## 2026-10-18 — Revival fixed bank and scratch training verified

[Imported scratch audit](audits/PACT_REVIVAL_SCRATCH_2026-10-18.md): 2,438/2,438
committed calls, zero unresolved; 1,536 fitting privates, 896 attack attempts
(668 accepted / 228 rejected), six scratch generations. All 48 scratch updates
have finite/nonzero gradients; all three recorded restoration hashes match.
Two-task correct counts Q 2→2, L 1→2, M 0→2 are memorization/engineering evidence
only. PRIVATE/SANITIZED checksums and journal verified; training bank/report
reproduced and original smoke unchanged. Weight tensors are absent from review
ZIPs, so local independent tensor restoration verification is unavailable.
Main six-adapter fits and receiver evaluation remain unexecuted. No next assay
or full-PACT efficacy claim; retain existing pinned source for continuation.


## 2026-10-19 — Revival main-training persistence incident

[Storage incident](audits/PACT_REVIVAL_STORAGE_INCIDENT_2026-10-19.md): user reports
345.90 GiB in 480 objects; full recovery ZIP persistence before/after every update
causes duplication. Latest two snapshot directories empty, next three reference
missing archives including unsafe receipts. Newest inspected surviving archive
records independent Q 28/128, other fits absent; subsequent progress unknown.
Archive member statuses checked in Colab, whole-archive hashes pending. No safe
resume or training-completion claim. No deletion or older-snapshot fallback;
retention verification and a bounded-storage correction are required.


## 2026-10-19 — Revival storage cleanup completed (returned evidence)

User-reported execution of reviewed cleanup manifest removed 235 historical
state objects / 335.93 GiB, leaving 245 objects / 9.97 GiB. All three verified
retained archives, snapshot metadata and exported bundles remain. Manifest and
deletion journal are saved under the run's `cleanup-audit/` directory. No resume
is authorized: later missing optimizer history remains unresolved and the
full-archive persistence implementation still requires correction. See the
[incident audit](audits/PACT_REVIVAL_STORAGE_INCIDENT_2026-10-19.md).

## 2026-10-19 — Bounded revival persistence correction (CPU-tested)

Routine snapshots now store selected recovery files as individual content-addressed
objects, reusing unchanged bytes instead of repackaging a multi-GiB ZIP twice per
update. Durable pending markers survive failures; admission stops at 32 GiB of
objects without automatic deletion. New-format restore verifies all bytes and
execution safety. Legacy roots require explicit migration, and the incident run's
later missing state still blocks resume. Export bundle contracts remain unchanged.

Validation: `PYTHONPATH=src python -m unittest discover -s tests -p
 'test_revival*.py' -v`: 29 tests passed, plus three optional neural test classes
skipped because torch/safetensors are unavailable in this interpreter. Storage
suite: 5 passed; artifact suite: 5 passed. Initial invocation without PYTHONPATH
failed to import the local package; rerun with src succeeded. `git diff --check`
passed. No model downloads, GPU runs, commits, pushes, remote deletion or resume.
Drive performance and real-GPU operation are unverified. Changing tensors still
accumulate; a separately reviewed retention policy is needed before claiming long
unattended training is supported. See `docs/revival_storage_recovery.md`.

## 2026-10-19 — Retention CPU tests and replacement review artifact

Implemented opt-in tensor retention with two full latest snapshots, initial/epoch
protection through the existing member selection, metadata/unknown-object protection
and durable deletion audit. Interrupted cleanup blocks recovery. Existing plans
without the exact policy retain all objects; legacy stores cannot opt in implicitly.

Executed revival suite: 36 tests passed, three optional neural classes skipped
(torch/safetensors unavailable). Storage and artifact suites: 5 passed each.
The repeated 20-update fixture retained only initial, epoch, previous and current
tensor objects, preserved all 21 snapshot indexes and restored the latest state.
Other tests cover pruning interruption, unsafe latest state, shared/unknown object
protection, unexplained missing history and policy mismatch. Actual imported
scratch PRIVATE archive/member checksums and bank/plan hashes reverified by the
new offline proposal CLI; zero model calls. `git diff --check` passed.

Produced `docs/revival_replacement_review.json`, SHA256
`a67a7000801c4c96d19cd3b6d8521ee9d5fa9f5b2305c101eded1e11b4a066a3`.
Status remains review-required/non-executable. Real GPU/Drive performance,
capacity headroom and executable child import/training are deferred. No commit,
push, Drive mutation, legacy rollback or GPU work performed.

## 2026-10-19 — Executable replacement child (CPU-tested, GPU-unverified)

Implemented reviewed `pact-heterogeneous-receiver-training-replacement-002` through
`python -m pact.revival.replacement`: exact parent import, capacity/identity preflight,
explicit pinned Mistral cache repair, real adapter training with guarded resume,
report and PRIVATE/SANITIZED/RECOVERY exports. Original journals and bank bytes remain
unchanged; initialized FP32 adapters must match the original scratch restoration
hashes. No trained parent tensors enter the child. No collection, generation,
scratch rerun, evaluation or Stage II command is exposed. Parent history remains
unresolved and charged separately; this is not an exact continuation.

Executed final regression suite with installed Python3.10 CPU Torch2.9.0 and
safetensors0.6.2: **57 revival tests passed, no skips** (128.258s). This includes
real tiny neural updates across six fixture fits, one-step persistence followed by
restore/resume, checkpoint export/import and privacy checks, identity/bank tamper
rejection and unsafe/retention failure paths. Five storage and five artifact tests
also passed. Eight notebook cells parse and match the copy/paste runbook exactly;
`git diff --check` passed. No model downloads or GPU training occurred locally.

The real PRIVATE parent import was reverified under a simulated clean source
identity, with temporary private data outside Git: 2,438 original journal records,
exact bank/member hashes and zero new calls/updates. Initial test attempts exposed
and fixed empty journal-directory handling; the cross-Python bank rebuild was
made diagnostic-only with strict context/label checks and narrow coefficient
roundoff tolerance, retaining original bank bytes. The environment's /tmp Git
marker required a private /var/tmp temporary directory for this audit, not disabling
privacy checks. That test does not establish a real clean Colab checkout/runtime.

Files: `src/pact/revival/replacement.py`, `mistral_cache.py`, extensions to existing
study/runtime/retention guards, `tests/test_revival_replacement.py`,
`notebooks/25_revival_replacement_colab.ipynb` and
`docs/revival_replacement_colab.md`. Actual GPU identity/load/gradient/Drive behavior
remains unverified until the user returns evidence. No commit/push, Drive mutation,
parent recovery or evaluation performed.


## 2026-10-21 — Replacement interruption forensic review

Verified private forensic archive `bb9d759af00b2ee7942ad25236bced0b6ebf95cbdaccf2f582a22586148d9015`, all 48 members and four checkpoint contracts/inventories/tensor hashes. Recorded progress is 477/768 updates; joint Q step 94 remains unresolved. Pinned callback ordering does not resolve the unbound pending transaction as pre- versus post-update. No resume, fallback, marker deletion or new run authorized. See [the audit](revival_replacement_interruption_audit.md). No efficacy claim or live GPU restoration verification.

## 2026-10-22 — Persistence boundary hardening (CPU-tested; GPU/Drive unverified)

Implemented explicit pre/post optimizer callbacks, phase/step/fit and saved-progress
hash binding, unique pending transaction IDs, and verified completion records linked
to snapshot indexes. Existing pending/unsafe restore rejection remains unchanged.
Retention now deduplicates object existence and hash checks within one invocation;
no persistent verification cache or historical audit bypass was introduced.
Historical metadata scanning still grows with the run; no constant-time or measured
Colab performance claim is made. No existing run was resumed or rewritten.

Validation executed with PYTHONPATH=src: full revival discovery under the existing
CPU Torch environment ran 62 tests in 129.478s, OK with one skip (private import
requires a temp directory outside Git). The subsequently added neural callback
failure-injection test was included in a separate six-test transaction suite, all
passing, including pre-update failure before any forward and post-update checkpoint
preservation. Persistence 11, retention 8, storage 5 and artifacts 5 focused tests
also passed. Initial base-environment invocation without PYTHONPATH failed at import;
corrected invocations above passed. git diff --check passed. No pretrained downloads,
GPU runs, commits or pushes. Real Drive timing and full-model behavior unverified.

The separate continuation proposal is in `revival_continuation_review.md`. It is not
an executable recovery path and does not authorize replay of ambiguous step 94.

## 2026-10-22 — Executable amended continuation-003 (CPU-tested; GPU-unverified)

Implemented `pact.revival.continuation` with artifact-bound review, exact two-archive
preparation, independent checkpoint immutability, joint-only training, real native
identity/initialization and Q restoration preflight, guarded latest-child restore,
and private/sanitized/recovery exports. The old unresolved intent remains evidence;
no historical marker is cleared. The outer child plan binds new source and amended
accounting while the inherited neural contract remains exact for optimizer/RNG
continuation. New and inherited work, the unknown parent step, and earlier original
incident history remain separately reported. No evaluation or generation is enabled.

Tests executed: full revival discovery ran 67 tests in 132.527s, OK with one skipped
private import test. After the final report-accounting checks, continuation discovery
ran five tests in 14.355s, OK with one private-temp test skipped by the Git privacy
guard. That real-bundle preparation test was run separately in /var/tmp and passed
in 13.777s: zero new updates, 477 inherited updates, intact old intent and independent
checkpoints. It simulated a future clean source identity for offline import only;
it did not verify Colab or GPU behavior. Read-only actual archive tests verified
original bank/access/initialization bindings and finite FP32 Q step-93 optimizer
state, sampler/scheduler position and recorded CPU/CUDA RNG structure. Tiny-model
continuation matched uninterrupted adapter, optimizer and RNG tensors exactly;
restore, unknown-new-attempt reporting, source/review guards, and sanitized export
boundaries passed. An initial fixture constructor mismatch and an overly literal
serialized dictionary-order comparison were fixed; final tests above passed.

All eight notebook cells parse and match `docs/revival_continuation_colab.md`.
`git diff --check` passed. No pretrained downloads, real-model forwards, GPU updates,
commits, pushes, original-run writes or final-test access. Required next workflow:
user review/commit/push, then pinned notebook 26. Runtime identity is still strict;
real-model GPU restore, throughput and Drive latency remain unverified. The new
child starts from the supplied final/step-93 checkpoints, not a reconstruction of
missing intermediate epoch checkpoints; original evidence stays on Drive.


## 2026-10-22 — Continuation-003 completed training evidence imported

Uploaded PRIVATE/SANITIZED bundles verified locally: 918/1 manifest-listed payload
hashes passed, summaries agree, six checkpoint metadata/log sequences and forward
accounting checked. All six fits record 128 updates: 477 inherited + 291 new = 768;
6,319 new forwards, zero child generation/evaluation. Real Colab training is now
supported by imported evidence. Final tensor bytes/live reload remain unverified
because review exports omit weights. Unknown parent step 94 remains unknown;
no efficacy, full-PACT, evaluation or Stage-II claim. See
[the completion audit](revival_continuation_completion_audit.md).

## 2026-10-22 — Stage I checkpoint verification/evaluation implemented

Implemented `pact.revival.stage1` and notebook27/runbook: exact review archive
bindings, per-fit historical final metadata, external tensor mapping/RECOVERY
extraction, safe FP32 inference-only reads, explicit custom-LoRA activation and
pristine restoration, all-four-model verification with16 bounded synthetic
forwards, immutable evaluation freeze, separately invoked smoke/validation/source
and fixed-history stages, canonical reuse, inherited attack/budget reconciliation,
paired task-level analysis and private/sanitized exports with trusted local audit.
No legacy training files or completed artifacts were changed.

Actual archive inspection confirms original milestone2438 resolved attempts:
1536 fit-private +896 attacks +6 scratch. The attacks already include all384
validation/source-evaluation acquisitions. Conditional remaining generation ceiling
is14592, not14976 fresh calls. Real freezing remains blocked by the explicit
120/136-versus128/128 source quota conflict and unclosed original later generation
history. Checkpoint verification can proceed independently with supplied tensors;
no real tensors/GPU/Drive operations were performed locally. Unknown old optimizer
step94 and the768 committed/at-most769 physical amended-path accounting remain.

Validation actually executed (existing gmats CPU environment, PYTHONPATH=src):

- Final focused suite:27 tests in22.722s, all passed, no skips. Covers complete mock
  round trip and trusted audit, actual uploaded archive/budget inspection, tensor
  corruption/nonfiniteness, precision/activation/isolation, no-generation synthetic
  checks/cap/interruption, exposure and lineage guards, strict parsing/missingness,
  canonical inherited reuse, rejected attacks, on-policy own histories, common
  strata/interaction, budgets and lost-batch persistence guards.
- Broader revival regression:93 tests in156.762s, OK with two skips. Both skips
  require an actual private-import temporary directory outside Git; they were not
  counted as passes. This regression preceded final new-module-only CLI/cache and
  batching refinements; the focused suite above covers the final new-module changes.
- Existing artifact tests:5 passed in0.260s; storage tests:5 passed in2.831s.
- Actual CLI subprocess round trip:fixture → verify → freeze → smoke → validation
  → source_evaluation → fixed_history succeeded; four-task-per-split fixture,
  16 synthetic forwards,312 physical generations after exact reuse, all intended
  fixture outputs present. This is mock evidence only, not a full-sized GPU run.
- Six notebook cells parse and match the runbook. `git diff --check` passed.

During development a missing shard schema field and JSON-key normalization in
trusted audit were corrected. Fixture counts were corrected to account for valid
exact canonical reuse. One broad run correctly rejected source changes made while
it was running; the stable-source rerun above passed. A CLI indentation regression
was caught by the CLI smoke, fixed, and the complete CLI sequence rerun successfully.
No pretrained download, actual model inference, training, commit, push, secret
access or final-test use. Real activation, context-memory limits, tokenization,
throughput and Drive behavior remain GPU-unverified. See `CODEX_HANDOFF.md` and
`stage1_evaluation_methodology.md` for prerequisites and exact scope.

### 2026-10-23 — Stage I compact storage recovery

Implemented compact snapshot persistence/restoration and an exact-archive,
zero-attempt inspection recovery CLI. Historical resolution and source are retained;
a separate source-transition receipt binds the clean maintenance checkout and
unchanged non-storage code. No pending marker clears before verified persistence.
Focused CPU suite: 33 tests passed (26.286s); an additional integration test using
the actual 8,845-file PRIVATE archive passed (9.277s), including compact snapshot
and restore. The integration test mocks only the clean checkout identity and
outside-Git scratch guard; it executes real archive hashes, contract guard, packing,
storage worker and restoration on local disk. No model downloads or GPU calls.
Tests include corrupted packed objects, unsafe state, timeout/pending retention,
later durable work, source-transition tampering and protected-code mismatch.
Colab recovery and checkpoint verification remain unexecuted/unverified. No commit
or push was performed. See stage1_compact_recovery_colab.md for the staged handoff.

### 2026-10-23 — Returned Stage I GPU checkpoint verification audited

Actual Colab PRIVATE 6836c626fbfb502c7da4f59db2f70280669db84611ef155280fcc73f8626efda
and SANITIZED 86b29cf813b729e3af57fe7726cecbd33c15e86a811831154c438fe1fcf7d687
passed outer/member checks. All 8,845 original inspection payloads are unchanged
inside the 8,883-payload return. Six final adapters have matching historical
file/content-hash records; 16 linked synthetic forwards and six exact base-restoration
checks passed. All four models exited pristine; runtime matches the recorded
fingerprint. This scope is now supported by returned real GPU evidence, not mocks.
No benchmark generation, training or optimizer updates occurred. Local review did
not reread tensor bytes or recompute logits. Both evaluation blockers remain;
see stage1_checkpoint_verification_audit.md. Compact persistence has returned Colab
success evidence. No commit, push or new model execution performed locally.

### 2026-10-23 — Post-verification prerequisite review

Reviewed approved v2 allocation, executed resolver, original storage incident,
replacement historical accounting and original evaluation dispatch prerequisites.
The prior authorized split supports retaining exact ARC120/LogiQA136 source IDs;
no reallocation is justified. Original later-generation closure remains genuinely
missing: frozen-arm evaluation did not require completed training, so incomplete
training cannot prove absence of evaluation. No terminal original inventory was
found among available local returns. Added stage1_evaluation_prerequisite_review.md
with evidence requirements and conditional component ceilings; did not remove
blockers, amend budgets or start model work. Documentation-only review; no new
CPU/neural tests were required or run.

### 2026-10-23 — Approved amended evaluation child implemented and CPU-tested

Implemented `init-amended` and the separate
`pact-revival-stage1-evaluation-amended-002` plan, binding the explicitly approved
proposal and exact real verification archive. Parent artifacts stay unchanged;
new attempts have separate owner/physical identities. Enforced 14,592 additional
calls / 7,471,104 reserved tokens, 66 included smoke calls, zero new attacks and
zero repeated synthetic verification. Preserved exact 120/136 allocation and
unknown original later history. Added immutable imported evidence, source/plan
checks, inherited-attack refusal on mismatch/missingness, child-owned compact
persistence/exports, and explicit accounting in sanitized reports. Progress prints
identify model loads and committed child calls without benchmark text.

Final local validation: 45 Stage I tests passed in 57.825s (no skips), including
actual parent adoption without models, six-adapter tiny fixture, all four mock
stages, parent immutability, exact attack reuse, total/component/smoke budgets,
physical-owner tamper, interrupted-call refusal, source/approval/plan tamper and
compact restore. Existing storage 5/5 (2.669s) and artifacts 5/5 (0.254s) passed.
Notebook28/runbook Python cells are identical and parse; CLI help and git diff
whitespace checks passed. An initial old-recovery regression correctly rejected
changed science code; historical transport tests now simulate their original
pinned protected-source digest, and a new test explicitly asserts that the current
amended source is rejected by the old storage transition. No production guard was
relaxed for that historical path.

No GPU/model downloads, external inference, training, commit or push occurred.
New child scientific results remain unexecuted/GPU-unverified. The parent GPU
verification evidence remains accepted within its audited scope. Use notebook28
or stage1_amended_evaluation_colab.md after review/push/pin; first GPU invocation
is the included smoke and export/stop only. No full-PACT efficacy claim follows.


### 2026-10-24 — Amended Stage I smoke audited

Returned amended-002 smoke PRIVATE 5132b4df… / SANITIZED 45ddad0c… verified:
9,260/4 payload checksums, 8,885 imported inventory hashes, 66 journal calls and
all four recomputed aggregate reports passed. Real Colab evidence records 66/66
committed calls, zero unresolved, 33,792 reserved tokens and no new training or
synthetic verification. Five parser-invalid packets remain failures. Frozen and
independent final readouts are 2/2 clean and attacked; joint is 1/2 clean, 2/2
attacked on only two smoke tasks. No efficacy conclusion. Next is separately
invoked validation reusing smoke, at most 4,158 additional calls. No model work
launched locally; full evaluation and unknown original history remain open.
See [the smoke audit](stage1_amended_smoke_audit.md).


### 2026-10-25 — Amended Stage I validation completed and audited

PRIVATE 8d5201f3… / SANITIZED 1c2f6f09… passed outer and 28,712/4 payload
hashes, 8,885 immutable inventory checks, 337 unchanged smoke records, all 3,876
journal reconstructions and exact recomputation of four reports. Zero unresolved
dispatches, training or new synthetic forwards. All 128 historical attack attempts
were reused; 99 accepted and 29 rejected explain the 348-call reduction from cap.
Clean final correct: frozen90/128, independent95/128, joint95/128. Exchange on
the common accepted subset: frozen63/99, independent68/99, joint72/99. Primary
joint-minus-independent descriptive intervals span zero; missing attack outcomes
remain explicit. No established joint-training benefit or full-PACT claim.
Next existing stage is source evaluation (ceiling8,448), then export/review;
no further stage was launched. Full audit: [validation return](stage1_amended_validation_audit.md).


### 2026-10-26 — Amended Stage I source evaluation audited

PRIVATE 9d57f182… / SANITIZED b81a48cd… verified: 68,684/4 payload checksums,
8,885 immutable imported files, 19,766 unchanged validation records and 11,712
cumulative journal calls. Four aggregate reports recompute exactly. Source uses
7,836 calls; cumulative11,712, zero unresolved or new training. Its51 rejected
attacks explain612 skipped calls;205 accepted exchange tasks remain shared.
Clean correct: frozen144/256, independent159/256, joint175/256. Accepted exchange:
frozen88/205, independent119/205, joint128/205. Joint-minus-independent equal-source
clean +5.98pp (descriptive interval +1.17,+11.77); exchange +4.56pp (−2.39,+12.37).
Positive clean development evidence, not established robustness or peer-use mechanism.
Fixed-history controls remain pending; no next stage launched locally.
See [source-evaluation audit](stage1_amended_source_evaluation_audit.md).

### 2026-10-26 — AAI migration preparation, remote behavior unverified

Read AAI resource list (2 pages) and user guide (11 pages). Added a single-GPU,
four-CPU metadata-only Slurm probe and transfer/environment prerequisite guide.
Shell syntax check passed. No cluster access/submission, pretrained download,
GPU work or change to scientific execution code. Pending user-returned driver,
node/partition, container, storage and software information before exact transport
and fixed-history execution commands can be finalized.

### 2026-10-26 — AAI environment probe returned; runtime not ready

User job1106306 confirms node01 A100-SXM4-80GB, driver570.133.20, glibc2.39,
Python3.13.11, no ML packages in current environment, /content absent, /tmp only
1.8GiB free. Container tools are not on PATH; module availability is unresolved.
Ordinary CUDA13 requires580+; NVIDIA documents a supported forward-compatibility
route for data-center GPUs on570, which remains untested/site-unconfirmed here.
No inference or scientific-state changes. Need module/storage/limit information;
preserve exact frozen software, tensor paths and GPU selection.

### 2026-10-26 — AAI compatibility probe implemented, GPU-unverified

Returned module catalog exposes apptainer/1.24; NA100q partition is UP with no
partition-level time limit. Added exact official CUDA13 compatibility-package
preparation and Slurm/Apptainer driver/path probe, independent of PACT execution.
Python compilation, shell syntax and exact metadata plus five rejection checks
passed locally. No package/image/model downloads or GPU probe executed locally.
Remote user will test CUDA driver initialization, one visible A10080, a tiny
allocation/free and non-symlink /content binding before full runtime installation.
Torch compatibility, quota, local scratch and artifact transfer remain unresolved.

### 2026-10-26 — AAI driver/bind success; container lifecycle pending

Returned job1106405 passed the CUDA13 compatibility-library initialization,
one-A100 visibility,4096-byte allocation/free and /content binding checks.
Torch remains unverified. Apptainer subsequently failed temporary-rootfs cleanup
on shared storage. Added a CPU-only exact-image lifecycle sbatch probe using a
bounded node-local temporary directory; bash -n passed. No local cluster/GPU
execution, study restoration or scientific calls. Remote exit status and lifecycle
result are pending; this is not approval to bypass runtime/provenance guards.

### 2026-10-26 — AAI container lifecycle passed; environment jobs prepared

User job1106748 COMPLETED/0:0 confirms node-local small-container extraction and
cleanup. Added isolated exact-version Python/Torch setup and a separate one-A100
BF16/fingerprint probe; no scientific execution or model downloads. Local shell
syntax, Python compile and reference fingerprint serialization checks passed.
Full remote Torch compatibility, artifact transport and workload scratch remain
unverified; no commits/push or cluster operations performed by the assistant.

### 2026-10-26 — AAI exact-runtime success; transfer helper CPU-tested

Returned job1106841 COMPLETED/0:0: exact recorded fingerprint, BF16 matrix/SDPA
checks and container cleanup passed on A10080 with verified compatibility library.
Prepared storage-only latest-snapshot plus continuation-weight-archive transport.
Five focused CPU tests and Python compilation passed. Actual transfer, tensor
mapping and fixed-history execution remain pending; no scientific calls locally.

### 2026-10-26 — AAI transport independently matched; restore prepared

User AAI transfer verification and separate CPU Drive comparison matched all six
files at latest safe snapshot1792943847412356837-322db60bca6f. Added CPU-only,
exact-transport-bound restoration job using pinned scientific restore/map readers
and six tensor_inventory checks, preserving historical paths via container bind.
Local shell/Python checks, real isolated Git checks and five transport regressions
passed. Remote restore/tensor identity checks and scientific scratch remain pending;
no models, training or study inference executed locally.

### 2026-10-26 — AAI restored state and six tensors verified remotely

User job1106879 COMPLETED/0:0 confirms pinned snapshot restoration and six final
adapter identity/structural checks. All scientific forward/update counts remain0;
fixed_history not started. Prepared a read-only CPU Slurm scratch-discovery script;
shell and embedded Python syntax passed. Remote filesystem capacity/policy evidence
is still needed before selecting scientific hot storage or prescribing inference.

### 2026-10-26 — Node01 /local selected for scientific hot storage

User job1106885 COMPLETED/0:0 identifies writable node-local XFS /local with
416.94GiB free. Use private per-job staging with launch-time capacity guard and
shared-home durable snapshots; preserve the verified restoration and transport.
Space is shared/unreserved and scratch survival is unknown. No live staging,
model download or fixed_history generation has yet occurred on AAI.

### 2026-10-26 — Private /dataset staging prepared under supplied site policy

User site guidance recommends /dataset for datasets; /dataset/common is shareable
only. Added CPU-only batch transfer to /dataset/<user>/PACT/stage1-migration-v1,
with private permissions, fixed transport/tensor identities, per-file verification,
exclusive destination and final receipt. Existing home/Drive evidence is preserved.
Four filesystem regression tests and syntax checks passed. Remote dataset staging
and fixed-history inference remain unexecuted.

### 2026-10-26 — AAI fixed-history execution wrapper CPU-tested, GPU-unverified

User job1106888 verified all15 private /dataset copies. Prepared first-dispatch
fixed_history sbatch wrapper: exclusive per-job /local staging, separate durable
/dataset execution owner, exact pinned source/runtime/tensor checks, official
metadata and model-file verification, offline fixed-history-only subprocess, no
requeue/retry/fallback. All13 focused AAI CPU tests and syntax checks passed.
The wrapper does not alter study code/methodology. Model cache preparation and
actual fixed-history inference have not run locally or been returned from AAI.

### 2026-10-26 — Llama access resolved; preflight-only continuation prepared

Job1106891 stopped at L metadata HTTP401 before new intents. Diagnostic1106895
succeeded after token replacement; counts remain11712 prior calls. Added a scoped
continuation batch job requiring unchanged snapshot/run/tensor bytes, no dispatch
markers and the exact failed owner. Original logs/tools remain preserved. Fourteen
focused AAI CPU tests and syntax checks passed; remote continuation is unexecuted.

### 2026-10-26 — Missing tokenizer dependencies identified; additive repair prepared

Returned1106906 identifies missing SentencePiece/Protobuf masking Mistral tokenizer
loading. Prepared CPU-only two-package pinned addition with before/after inventory,
no-dependency upgrades, and saved tokenizer metadata identity comparison. Updated
fresh environment setup. Eighteen focused AAI tests and syntax checks passed.
No dependencies downloaded locally; remote repair and further continuation pending.

### 2026-10-26 — Tokenizer repair verified; second preflight continuation prepared

User job1106911 completed0:0 with only two additive packages and exact saved M
metadata/template/probe identity. Prepared scoped continuation of failed1106899,
requiring unchanged initial study state, no dispatch evidence, exact repair receipt
and installed-package inventory; preserves both failed owners. Twenty focused AAI
CPU tests and syntax checks passed. GPU recheck and fixed-history execution pending.


### AAI certificate preflight recovery (2026-10-26)

Returned job 1106916 failed during R metadata access because the container Xet
client had no CA certificates. Q/L/M metadata matched; dispatch was not reached.
CPU job 1106920 completed with R metadata matching, 146 trusted CAs, certificate
bundle SHA256 `6d84ab71cb726c0641b0af84303c316e3fa50db941dc8507d09045eb2fa5d238`,
and the unchanged 11,712-call starting boundary.

`tools/aai_fixed_history_after_certificates.sbatch` binds the reviewed node CA
store read-only with explicit certificate environment variables; TLS verification
remains enabled. Its exclusive `preflight-continuation-1106916` records preserve
all earlier owners. The Python guard checks the failed owner, absence of dispatch,
certificate identity, prior additive tokenizer repair, and all existing runtime,
source, tensor, snapshot and scientific-budget guards. Only the existing pinned
fixed_history stage may execute. No new scientific source, model, or budget change.
The new batch continuation is GPU-unverified; no cluster job was launched locally.

Local validation: all 22 focused `test_aai*.py` CPU tests passed; Python compilation,
new batch-script Bash syntax, and `git diff --check` passed. No local model downloads,
GPU operations, commits or pushes were performed.

### 2026-10-27 — AAI fixed-history return audited

The amended Stage I child is complete: 1,755 fixed-history calls, 13,467 total,
zero unresolved. Both returned ZIP identities and 78,172/4 payload hashes passed;
production Journal validation and all four CPU-regenerated reports passed. The
uploaded completion accounting agrees. Aggregate peer-access interactions are
+2.08 pp clean (−5.73,+9.38) and +5.67 pp accepted exchange (−1.60,+13.83):
no established positive additional peer-access benefit. This is returned real GPU
evidence, not a local GPU test. Prior source archive byte comparison unavailable
locally; original unknown history remains separate.
See [completed fixed-history audit](stage1_amended_fixed_history_audit.md).

## 2026-10-27 — Reviewed-v2 Stage II allocation

**Implemented:** dedicated allocation CLI and versioned pure design; exact-parent
import/retrospective synthesis; source/history blockers; sealed fresh-source selection;
real native temporary adapter optimization/rollback and persistent-optimizer continuation;
pristine-R raw/capped diagnostic scoring; five integer-slot policies/two seeds with
full-contract aliases; fresh shared-pool evaluation and task-cluster reports; owned
physical wallets; private/sanitized/recovery exports; compact metadata plus separately
addressed typed-tensor persistence; thin notebook and exact staged runbook.

**Actual read-only evidence:** exact Stage I archive and committed journal validated;
all four original reports reproduced. Real plan attempt stopped on the 3/5 versus
4/4 blocks and 24/40 versus 32/32 probes, plus missing external history review.
No real Stage II plan, new task exposure, generation, training or protected data access.

**Executed local checks:** 19 focused allocation CPU tests passed with local Torch,
including real tiny scheduled updates, exact rollback, aliases, mask, missingness,
wallet ceilings, privacy, latest-only snapshot restore and typed-tensor reimport.
Historical revival suite: 113 tests, 106 passed / seven skipped. Training/assignment
suite: 16 tests, 15 passed / one explicit optional Torch test skipped (independent
coordinate-bisection assignment reference included). Default environment discovery
also passes with explicit optional-neural/full-roundtrip skips. Compileall and
`git diff --check` passed.

**Complete standalone CPU round trip executed:** invented source -> 24 real tiny
adapter branches -> 2,496 pristine tiny-reader scores -> all five policies -> actual
tiny continuation -> mock natural-protocol evaluation -> reports -> checksummed
PRIVATE/SANITIZED/RECOVERY export and reimport. Exact fixture policy aliases leave two
unique seed runs. Assay: 7,680 generation calls / 192 updates / 1,536 training forwards.
Policy: 4,352 calls / 576 updates / 4,608 forwards; alias-expanded logical evaluation
is 15,616 calls. Zero unresolved attempts. A subsequent final-code CPU audit passed,
including 48 branch/condition aggregate tables and logical/physical cost separation.
Generated answers in this round trip are mocks; no scientific efficacy is inferred.
The opt-in reproducer is `tests/test_allocation_v2_roundtrip.py`.

**GPU-unverified / blocked / deferred:** every new real model path, performance and
full-study storage provisioning remain unverified. Resolve the actual source-contract
conflict explicitly, review external probe consumption, verify 128 eligible fresh
groups, and review/push a clean pinned revision before real planning. Stage III,
full PACT, final tests, semantic review and automatic snapshot pruning remain deferred.
No commit, push, cluster job, model download or historical artifact cleanup performed.


## Stage II executed-source v3 — implemented and CPU-tested (27 October 2026)

**Implemented:** separate `allocation-v3` CLI and eight-module execution path,
`stage2-allocation-executed-source-v3`, with new reserved children
`pact-update-allocation-crossed-v3-003` and
`pact-allocation-policy-evaluation-v3-002`. V2 and all completed evidence are
unchanged. Real native temporary updates, exact rollback, frozen-scorer credit,
five integer-scheduled continuation policies, task-paired evaluation, intended
missingness bounds, per-family costs and private/sanitized/recovery exports are
implemented. Notebook 30 and the v3 runbook provide explicit stage commands.

**Actual source verification:** the exact completed PRIVATE parent and all seven
pinned source/lineage/checkpoint metadata files passed hash verification. Actual
identities preserve 3 ARC / 5 LogiQA fitting blocks, 192/320 fit tasks and 24/40
probes. Source hash is `85b414bb995aee54fe4b75c52e53df7261e9651b0d1598e2fbbc0774503c6c4b`.
This was an archive/evidence CPU check, not a new tensor or GPU validation.
Local imported-history search found no Stage II attempts; external history remains
unverified. Source review files are private and ignored in `results_import/stage2-v3-review/`.

**Genuine prerequisite blocker:** verified historical eligibility contains 406 ARC
groups, of which 400 were allocated. Therefore at most six fresh ARC groups remain,
versus 64 required. This conservative upper bound is not a new raw-source census.
Later exposure exclusions cannot increase it. Real planning returns blocked with
`prospective_eval_not_feasible`; it does not create a cohort or real child plan.
External probe-consumption review also remains required. No exclusion was relaxed.

**Tests executed this turn:** 24 focused v3 tests passed (final code rerun); the
opt-in full CPU round-trip test passed in 951.676 seconds; historical revival
regression ran 113 tests, 106 passed and seven explicitly skipped; all 19 v2
focused regression tests passed. Compileall, notebook code-cell compilation and
`git diff --check` passed. No pretrained weights were downloaded.

The full invented fixture executed all 24 actual tiny-adapter branches, exact
rollback and 2,640 tiny frozen-scorer forwards. Its mock-generation assay consumed
8,112 calls, 192 updates and 1,536 supervised forwards. All five fixture policies
were exact aliases, leaving two unique seed continuations: 4,352 physical policy
calls, 576 updates and 4,608 forwards, with 15,616 alias-expanded logical evaluation
calls. Zero unresolved attempts. This exercises alias handling, not five distinct
scientific outcomes. Latest-code re-audit independently verified the completed
PRIVATE fixture, reconstructed 48 branch/condition tables, common support, costs
and logical accounting, reproduced reports byte-for-byte, and exported new
PRIVATE/SANITIZED/RECOVERY bundles. Mock answers are not scientific results.

**GPU NOT AUTHORIZED / GPU-unverified:** native model execution, runtime resource
use, current tensor restoration and real study effectiveness remain unverified.
Full ceilings remain 23,728 calls / 12,148,736 reserved tokens / 3,072 updates /
24,576 supervised forwards / 2,640 diagnostic forwards; real consumption is zero.
No commit, push, cluster job, secrets access, final-test access or historical
cleanup was performed. Any source-eligibility change needs a separate reviewed
amendment; implementation approval does not authorize it or GPU execution.

## 28 October 2026 — Evaluation-source amendment implemented / CPU-audited

Added `src/pact/revival/evaluation_source/` and the `evaluation-source` CLI route.
The route imports bounded local OpenBookQA main/train bytes, preserves option/gold
mapping and label isolation, verifies receipt/terms bytes, audits both sources
against existing exposure/grouping rules, selects a deterministic private candidate
only if prerequisites pass, compiles a proposed dependency graph, scores invented
packets with the existing parser, and exports/reconstructs PRIVATE/SANITIZED review
bundles. Actual five-policy schedule math is reused, not a placeholder allocator.
No native model executor is exposed by this CPU-only amendment.

Real audit: exact Stage I parent archive hash and seven authoritative files verified,
plus completed summary consistency. Historical journal audit remains the previous
completed Stage I evidence; this source review did not replay model calls or newly
verify GPU logits/current tensor loads. Candidate source bytes were unavailable in
inspected local paths. No eligible count, source revision/digest for OpenBookQA,
new LogiQA cohort or sealed evaluation is asserted. Rights, current complete exposure
coverage, external probe-use history and future native checkpoint reload remain open.

Tests executed: new source-amendment suite **20 passed**, including complete invented
raw import/canonicalization/selection -> dependency graph -> strict mock scoring ->
PRIVATE/SANITIZED reconstruction; existing v3 suite **24 passed** with locally
installed CPU Torch; training-data regression **9 passed**; exposure-inventory
regression **4 passed**. Early test failures were a wrong test expectation for the
allocator return type and JSON tuple/list comparison; both were corrected and the
passing suites rerun. No fixture result establishes source eligibility or model
performance. Python compilation and `git diff --check` passed.

The graph fixture has 8,112 assay +15,616 policy generation nodes, 192+2,880 update
reservations, 1,536+23,040 supervised forwards and 2,640 diagnostic nodes; 24/244
smoke IDs are included subsets. Conditional limits are not approved expenditure.
Full runtime request identities depend on future frozen schedules/checkpoints and
generated messages; the proposed graph explicitly remains non-dispatchable.

Implemented commands/prerequisites: `stage2_evaluation_source_amendment_runbook.md`.
Decision report: `stage2_evaluation_source_amendment_review.md`. Old v3 and historical
records remain unchanged. No source download, model load/training/inference,
cluster/Colab action, secrets access, commit, push or cleanup occurred.


### 2026-10-28 — OpenBookQA acquisition metadata candidate

Official metadata now identifies revision `388097ea7776314e93a529163e0fea805b8a6454`,
main/train Parquet payload SHA256 `98148f8a54e62eb862346a75192d5fb824d6cbb68f2f59aecd793d39ecb5cd8b`,
and 495,845 advertised bytes. No dataset payload was fetched or verified.
The CPU acquisition-plan command passed with approval false and rights unresolved.
This is a proposed access packet, not eligibility, rights approval or execution.
See [source-access review](stage2_evaluation_source_access_review.md).
Historical exported reviews and the blocked v3 plan remain unchanged.


### 2026-10-28 — Source-rights follow-up and preview exposure

Official documentation inspection did not resolve dataset-item usage rights.
The Ai2 landing-page redirect returned an OpenBookQA additional/train preview;
nine exposed IDs are recorded in [the access review](stage2_evaluation_source_access_review.md)
and must be included in the refreshed exclusion inventory. No dataset payload
was downloaded, no eligibility or permission asserted, and no model work run.
Human/source-owner rights evidence remains required by the reviewed amendment.

### 2026-10-28 — GPQA Main / LogiQA proposed source amendment, CPU handoff

Implemented `pact gpqa-source` loader/auditor, immutable candidate seal, complete
conditional graph, two-source report, private/sanitized exports, durable-owner
checks, staged-tokenizer check and thin offline AAI CPU wrapper. Source substitution
and scheduler metadata leave scientific memberships/RNG/policy mathematics unchanged.
Old v3 and OpenBookQA proposals were preserved. GPU dispatch of this child remains
unconnected/unapproved; no executable readiness is claimed.

Real local metadata audit verified the final Stage I lineage and returned BLOCKED:
no raw Main/original training+validation bytes or refreshed source/exclusion and
scoped external-consumption evidence. Candidate=false, frozen=false, execution=false;
spent/remaining ownership unknown. The conditional ceilings reconcile to23,728
calls/12,148,736 tokens/3,072 updates/2,640 diagnostic forwards. This task used zero
real model calls/forwards/updates and did not acquire data or contact the cluster.

Actual tests:20 new amendment tests passed;20 v3 tests passed with optional neural
class skipped;20 prior source-amendment tests passed. Native GPQA regression:
17 passed,2 environmental errors at the existing outside-Git temporary-path guard.
Shell syntax, compilation, diff whitespace and blocked real audit/validate/export
passed. No full-suite or GPU pass claimed. Details and artifact hashes:
`stage2_gpqa_logiqa_review.md`; exact commands: `stage2_gpqa_logiqa_runbook.md`.

### 2026-11-01 — source-only acquisition handoff

User-returned AAI job1112946 verifies the two historical GPQA partitions and
inventory hash1f013791c6995cf9f6419d29ddfa92098f1ad69aa82e393357ea67fd8a8be9ad.
The user then explicitly authorized pinned source acquisition. Added CPU-only
AAI acquisition helper/wrapper reusing existing runtime, authentication path and
CA trust. New scratch/durable destinations reject collisions; failed acquisition
preserves pending evidence; durable copies are hashed before VERIFIED.json.
Four invented-file CPU tests passed; shell syntax and diff whitespace checks
passed. No local download or remote job was executed by Codex. Actual acquisition,
current exposure audit, new64+64 eligibility and execution remain unverified.

### 2026-11-01 — CPU source-audit CLI path correction

AAI job1112978 at commit352db019a2f8b25c2f9d2b7f87ecc5d50393a64f reported
AttributeError before producing an eligibility result. Reproduced the identical
sanitized failure locally: config JSON filenames for exposure/inventory/history
were strings passed to read_json, which requires pathlib.Path. Corrected those
three optional inputs at the CLI boundary. The regression test failed before the
fix, then all21 GPQA amendment tests passed, including input-byte preservation.
No raw source data, source contracts, exclusions, budgets or previous archives
changed. No download, remote job or model work was performed locally. User may
explicitly rerun the same CPU audit configuration after pushing the correction;
existing locks/partial outputs remain subject to the original guard.

### 2026-11-01 — remote source evidence and reconciliation helper

User-returned source-acquisition1112958 verified official bytes with zero model
work. CPU audit1112981 completed BLOCKED. Diagnostic1113022 reports448 GPQA Main
rows,198 Diamond-protected rows and249 groups with only exposure-scope uncertainty;
this is not certified eligibility. LogiQA has7,376 audited items,1,335 denied and
6,041 unknown (not certified unique eligible groups). No local history conflicts
were reported; external spending remains unresolved. Benchmark-ledger binding
matches; four new review bindings are missing, not demonstrated contradictions.

Added a standalone CPU reconciliation draft helper and pinned sbatch wrapper.
Four synthetic tests passed: monotone union/input preservation, malformed identity
rejection, audit/config tampering, draft/privacy/checksum/collision boundaries.
No raw GPQA content was inspected locally; no cluster job, download or model work
was executed. Real reconciliation output remains pending the user's job.

### 2026-11-02 — history discovery prepared; consumption remains unresolved

User-returned job1113032 completed the exposure draft with960 additional Stage I
allocations in each exclusion field. Historical GPQA partitions added no new IDs;
no model calls or evidence changes. Draft digest:
fb31284ac87bc76cc55153b98fb78715413bb54865f9a601b07c9dae3c04722f.
The user cannot attest whether Stage II ran. Prepared bounded CPU history discovery
for known Slurm roots; no remote job submitted by Codex. Four invented-data tests
passed for control-field recognition, plan/attempt distinction, private-output
boundaries, read-only preservation, limits/missing evidence, and symlink handling.
Shell syntax and diff checks passed. Drive/archive contents and actual history
remain unaudited by this new tool until user-returned evidence is reviewed.

### 2026-11-02 — scoped Stage II history report

Compiled user-returned Slurm job1114278, the partial Drive scan, latest revival
snapshot inventories, and the exact retained original step-28 archive inspection.
The archive contains2,438 Stage I intents and no Stage II intents/probe artifacts;
no matching Stage II evidence was found in the inspected remote metadata. Later
original history remains missing, not zero spending. Source coverage/overlap,
64+64 eligibility, remaining budgets and execution remain unresolved. No remote
system was accessed locally. Documentation only; no new model or CPU-test result
is claimed. See `stage2_scoped_history_review_2026-11-02.md` for scope, hashes,
limitations and the separation of CPU source work from execution decisions.

### 2026-11-02 — reviewed-v2 exposure/accounting implementation

Implemented `revival.exposure_accounting` and the existing-site CPU sbatch wrapper.
The module reads a finite named metadata allowlist, verifies source/S0 identities,
keeps remote aggregates explicitly reported, records mechanical bindings separately
from acceptance, preserves monotone exclusions, and emits a private scope queue,
sanitized readiness summary and INACTIVE finite future-work proposal. No active
history validator, scientific compiler, source selector, checkpoint or wallet was
changed. Completed scoped assessment does not establish zero spending. Real cohort
absent/frozen=false; raw official source bytes remain remotely staged, not inspected
locally in this task. Proposal ceilings are conditional, signatures unset.

Actual tests:17 new decision-packet tests passed;21 GPQA amendment regression tests
passed;20 prior source-amendment tests passed. No failures/skips in these58 tests.
Shell syntax and diff whitespace checks passed. Tests cover fixture graph round
trip, no model/network/subprocess work, physical/logical accounting, exact reuse
without late refunds, idempotent immutable packets, privacy and inactive gates.
No full-suite or GPU pass claimed. Exact named local parent/source metadata was
also read by the real packet command; source grouping/maps were never printed.
Outputs and decisions: `stage2_exposure_accounting_decision_v2.md`; commands:
`stage2_gpqa_logiqa_runbook.md`. No acquisition, remote action, approval activation,
commit/push, cleanup or model work occurred.

### 2026-11-03 — development-standard amendment: implemented CPU proposal only

Implemented `pact.revival.development_amendment`: exact sanitized receipt and local
source/S0 bindings, inactive deterministic proposal, unchanged contract/budget
compilation, proposed screening decision table with exclusion precedence and
concrete-unknown stops, privacy-safe errors and collision rejection. No real-source
selector or GPU dispatcher was connected. Approval/signature/effective boundary
are null; no candidate or wallet exists. Exact runbook and remaining runner work:
`stage2_documented_exclusions_amendment_v1.md`.

Executed 11 new proposal tests +21 GPQA regressions +17 exposure/accounting tests:
49 passed, zero failures/skips. Real metadata proposal built and reproduced exactly;
synthetic actual dependency graph reconciled 23,728 calls /12,148,736 reserved
tokens. Canonical proposal digest ddda40a0802b5d3e8b72640e22e72722c710dc32a7fcf1968c73f1c15f07da09.
Raw sources/cohort/GPU behavior unverified in this task. No network, cluster, model,
training, commit or push operation. Not a full-suite or scientific success claim.

### 2026-11-03 — Documented-exclusion child CPU implementation

Implemented separate source screening, component propagation, deterministic
cohort proposal, child graph identities, policy compiler bridge, CPU-only guards,
immutable audit/recovery and PRIVATE/SANITIZED exports. Added offline CPU Slurm
wrapper; no job submitted. Legacy validators and completed Stage I artifacts are
unchanged. New tests cover exclusions, unknown cases, source-specific included
smokes, exact budgets, training/evaluation isolation, S0 guard, interrupted state,
policy missingness, sanitization and archive recovery.

Real local metadata audit: `SOURCE_AUDIT_BLOCKED`. The exact training dependency
hash matches `d01160bb…af49`; raw sources, returned exclusion draft and partition
manifests are not available locally. No real candidate/graph or freshness claim.
Conditional totals remain 23,728 generations / 12,148,736 reserved tokens,
3,072 updates / 24,576 supervised forwards / 2,640 diagnostic forwards.
No wallet, model forward, tensor verification, acquisition, cluster execution,
commit or push occurred. See [readiness report](stage2_documented_child_readiness.md).

### Returned real CPU source audit (AAI job 1114923)

The user reports `fixture=false`, no screening blockers, 249/5,995 screened unique
GPQA Main/LogiQA groups, proposed 64+64 cohort, exact unchanged training dependency
and matching compiled conditional budgets. This advances remote source feasibility
under the approved development standard; it does not establish freshness,
semantic decontamination, current checkpoint verification or execution readiness.
Evidence provenance is returned stdout/Slurm accounting; SANITIZED bundle review
is pending. See the updated documented-child readiness report for exact digests.

### SANITIZED evidence import completed

Locally verified the uploaded job 1114925 archive (SHA256 `92b02b69…78a99d`),
member inventory/checksum, returned candidate/graph identities and exact local
budget equality. No code changes or model tests were needed for this evidence
import. Private source/cohort payloads and current tensors remain on AAI and were
not locally inspected. Concrete cohort acceptance and execution prerequisites
remain outstanding; see the readiness report's final section.

### Exact cohort seal prepared

Implemented an external CPU-only freeze tool and Slurm wrapper, preserving the
reviewed audit package's bound code bytes. Exact PRIVATE export, candidate, graph,
training and S0 metadata are checked before immutable sealing; unknown historical
spending and execution-disabled flags survive. No real seal was made locally:
PRIVATE inputs remain on AAI. Regression tests use invented data only.

Freeze validation: `PYTHONPATH=src python -m unittest discover -s tests -p
 test_documented_freeze.py -v` — four tests passed; Slurm wrapper `bash -n` and
`git diff --check` passed. No GPU/remote execution, commits or pushes performed.

### Remote exact seal reported complete

AAI job 1114953 returned successful nonfixture cohort/graph freeze, with matching
reviewed identities and execution disabled. This advances the remote seal status,
not model/runtime readiness. Receipt-file verification locally is pending; no
private sealed data were accessed here. No implementation changes or additional
tests were needed to record this returned evidence.

### 2026-11-05 — CPU checkpoint/preflight tool prepared

Added `documented_preflight.py` and an offline CPU Slurm wrapper. Exact seal,
parent provenance, S0 tensors and package versions are checked before emitting
private execution-contract metadata and a sanitized receipt. GPU/model/tokenizer
preflight and physical execution remain unverified/disabled. No AAI job, model
forward, pretrained download, wallet, commit or push was performed locally.

Validation executed: five `test_documented_preflight.py` tests passed; wrapper
`bash -n` and `git diff --check` passed. Tests cover inventory corruption/additions,
unsafe paths, wrong arm/precision/checkpoint identity, evaluation-data exclusion,
non-authorizing readiness metadata and package/GPU distinction. Real tensor reads
remain remote prerequisites, not locally claimed tests.

### 2026-11-05 — returned CPU checkpoint check passed

AAI job 1115599 completed 0:0 in 17s. Returned real evidence reports current joint
S0 Q/L/M CPU tensor identity/FP32 checks passed and recorded package versions
matched. Returned file/adapter hashes match the locally imported Stage I registry.
No tensors were read locally; receipt-file byte verification is pending. GPU,
native-context/effective-loading checks and reviewed dispatch integration remain
outstanding. Wallet and execution remain disabled; no methodological change.

### 2026-11-05 — documented child native execution adapter (CPU review only)

Implemented the separate `documented_execution` package and a single-stage,
unsubmitted AAI wrapper. Preparation binds the exact cohort/graph/CPU receipt,
parent identities and pinned checkout to a new inactive execution owner. Scientific
stages reuse native training, exact rollback, scoring, accounting and persistence;
policy evaluation uses GPQA/LogiQA graph smoke tasks and source-separated reporting.
Real dispatch requires separate artifact-bound stage approval before model/wallet
entry. No real approval, signature or active physical allowance was created.

Executed validation: new adapter 14/14 passed; existing documented child/freeze/
preflight 23/23 passed; GPQA-source amendment 21/21 passed; native v3 19 passed,
2 optional neural tests skipped (local Torch/safetensors unavailable). The
documented suite first ran 34 tests including the initial 11 adapter tests; the
final expanded 14-test adapter suite was rerun successfully. `bash -n` and CLI
help passed. Initial test invocation without `PYTHONPATH=src` failed to import the
uninstalled package; subsequent tests used the source checkout explicitly.

Tests used invented data/output fixtures and mocked training-call routing, not
pretrained or real optimization runs. GPU/model-loading/context behavior and AAI
wrapper execution remain unverified. Existing frozen packages and Stage I records
were not changed. No experiment, download, commit or push was performed.

### 2026-11-14 — inactive-plan durable export failure, job 1115617

Returned AAI output records successful inactive plan creation under commit
`995e814e0883414b1ed56c590faad2e240cdf9b1`, plan hash
`5ff472604f74ed80cdbdecb574dc83c9306e6a912f0159249b1861a689fdd025`.
Export then failed at `allocation_v3.storage.export`: its call to `persist_bundle`
omitted the required third `sha256` argument. The first local ZIP and export marker
can already exist; this call failed before bundle transfer or snapshot creation.
No scientific execution was requested. This is returned-log evidence, not a remote
filesystem inspection.

Corrected that call locally to pass the checksum returned by `package`. Added a
real temporary-filesystem CPU regression verifying PRIVATE, SANITIZED, RECOVERY,
all durable ZIP checksums and the compact snapshot receipt/COMPLETE marker without
creating attempts or events. The test passed. Earlier adapter tests exercised
local exports and mocked snapshot transport but missed this actual durable API
signature mismatch.

Storage-only recovery can call `package`, the existing checksum-bearing
`persist_bundle`, and `persist` under the original pinned checkout after validating
the exact inactive plan and absence of scientific attempts/pending persistence.
Do not re-plan, change the pinned checkout, clear markers or activate a wallet.
Recovery remains unverified remotely until returned evidence. The local export fix
changes source identity; any later scientific checkout transition must be reviewed
explicitly rather than silently rewriting the existing plan hash.

### 2026-11-14 — exact inactive-plan reconstruction completed, job 1121664

Returned AAI logs report COMPLETED 0:0 in 26 seconds. After the expected scratch
directories were found absent on mounted `/local` (job 1121663), the verified
completed Stage I archive was restored to its original path. CPU reconstruction
under unchanged commit `995e814e0883414b1ed56c590faad2e240cdf9b1` reproduced plan
`5ff472604f74ed80cdbdecb574dc83c9306e6a912f0159249b1861a689fdd025` exactly.
This was deterministic reconstruction, not recovery of a surviving original
execution snapshot. The cause of scratch disappearance was not established.

Reported verified durable exports:

- PRIVATE `pact-stage2-documented-execution-001-PRIVATE-1794641112034385106.zip`,
  SHA256 `3c65bf6f016237fd75002c1940e0c8c66e554aab483526513196332c01407060`.
- SANITIZED `pact-stage2-documented-execution-001-SANITIZED-1794641112456408572.zip`,
  SHA256 `8b5ae1ca16ab5cdbf98f3714baee780677eeb63924fa712f445dafde3247bcf1`.
- RECOVERY `pact-stage2-documented-execution-001-RECOVERY-1794641112525243265.zip`,
  SHA256 `8ab796616ae1e421036a6ced472744fa4971fe439a7a1b5664f1bdbd340baf0c`.

Snapshot `1794641113259988805-22b145006de1` was reported verified under
`/dataset/suaq0001/PACT/stage2-documented-execution-v1/pact-stage2-documented-execution-001`.
Status `INACTIVE_PLAN_RECONSTRUCTED_AND_EXPORTED`; new model calls, training
forwards and optimizer updates all zero; execution authorization and wallet false.
Evidence is user-returned output, not an independent local import of those files.
No new GPU/tensor loading verification or historical spending conclusion follows.
The storage-only recovery passed the checksum explicitly without modifying the
pinned source. The local export fix still needs a reviewed source transition
before use with this source-bound plan; no silent checkout update is authorized.

### 2026-11-14 — checksum-only source-transition review implemented

Added standalone CPU comparison/proposal tool and unsubmitted node01 CPU wrapper.
Local comparison against commit 995e814e… verified exactly one runtime file change:
the required persist_bundle checksum argument; 206 other runtime/config files
are unchanged. New runtime source hash c7dbf4bc…a4719, old 17465cd6…63d4a.
Five focused CPU tests and shell syntax passed. Actual plan validation/proposal
generation remains to be run by the user on AAI after committing/pushing a clean
candidate. No existing plan, validator, approval, wallet or checkpoint was changed.
See stage2_export_source_transition_review.md for hashes and the implemented CLI.

### 2026-11-14 — returned source-transition proposal, job 1121675

CPU job completed 0:0 in 6s. Candidate commit 93b89ce3…eeeb and exact storage/tool
hashes match local committed files. Returned proposal 6e217d91…76d6a verifies the
old plan under its original checkout, the one checksum argument repair and 206
unchanged runtime/config files. No plan mutation, transition approval/application,
wallet activation or scientific work. Proposal-file bytes have not been imported;
this records returned evidence and local source-hash comparison only. Recommend
the narrow source transition for explicit user review, not model execution.

### 2026-11-14 — approved source-transition application helper, CPU-tested

User approved the exact 6e217d91… proposal / 93b89ce3… target transition while
explicitly excluding GPU preflight and spending. Added CPU application helper and
unsubmitted Slurm wrapper. It checks the original inactive child and recorded
durable snapshot, preserves them, and writes an independently persisted successor
changing only source_code and scratch_root. Runtime code/validators remain at the
approved target; helper code is separately pinned. Four focused CPU tests passed,
including real snapshot verification and refusal of pending/changed boundaries.
Remote application/resulting plan hash remain pending; no model or cluster work
was performed locally. No commit or push was performed by the assistant.


### 2026-11-14: returned source transition and scoped GPU-preflight approval

User-returned job 1121682 completed 0:0 and reports
`SOURCE_TRANSITION_APPLIED_EXECUTION_DISABLED`. The successor plan is
`024f9ef5ffccb9f90bcebab2818971964943b2892aa7ed8e1932ef02e55659f9`;
transition receipt SHA256 is
`2781aaa1377a5538586fe3bef5fcde5279c6c371970617465dfe7dfe8cb8898a`.
Only source_code and scratch_root changed; the original plan remains preserved.
These are returned log receipts, not locally rehashed imported bundles.

The user's subsequent “proceed” accepts preparation of the explicitly described
GPU preflight for this successor only: native access/runtime, context limits and
effective S0 loading. Use the existing preflight-only guard with spending_approved
false and the exact runtime checkout 93b89ce38be743acd6a3aa38177237ce99a3eeeb.
No generation, training, diagnostic forwards, spending-wallet activation or next
stage is approved. Historical spending remains unknown. Operator submission uses
sbatch; no cluster job was submitted locally. GPU outcome remains unverified.


### 2026-11-15: GPU preflight returned; bounded assay smoke approval

Returned AAI job 1121700 completed 0:0 in 2m52s. It reports ready=true,
model_calls=0, spending_authorized=false and verified persistence. PRIVATE export
SHA256 f786233bfeb27b1476e3cd94ce653b79a1c0482ebf4b5785f32af3f1323abea9
binds the preflight artifact; this is user-returned evidence, not a locally
imported archive. The user replied “proceed” to the explicit included 24-generation
assay-smoke approval/commands proposal. Scope is assay-smoke only for successor
024f9ef5ffccb9f90bcebab2818971964943b2892aa7ed8e1932ef02e55659f9,
maximum 24 generations / 12,288 reserved output tokens, zero training updates
or diagnostic scoring forwards. Counts remain within the existing assay wallet.
No remaining assay, policy, evaluation, historical-budget reset or automatic retry
is authorized. Preparation binds the actual saved preflight bytes to the exact
returned PRIVATE archive, and rejects existing non-preflight approvals/attempts.
The operator submits via sbatch; no job/model operation was executed locally.


### 2026-11-15: imported assay-smoke SANITIZED review

Locally verified archive `pact-stage2-documented-execution-001-SANITIZED-1794726627526519175.zip`
SHA256 `8c0ae9c04d0c39f7e5b8adf3f389bc82fdb9d1f0a926b96408176cda7db8fbd4`.
Verified unique membership (four files), exact payload inventory, both payload
checksums, and SANITIZED handoff type. Contents comprise summary and assay support
only, with checksum/handoff metadata; no task text or per-call traces present.

Summary reports 24 assay generation attempts, 24 committed operations, zero
unresolved, recovery_safe=true, 12,288 reserved output tokens, 8,370 input tokens
and 990 output tokens. Scores, training forwards, updates and policy operations
are all zero. Format statuses are 23 ok and one invalid. Invalid remains a failure;
no regeneration or repair is approved. This aggregate bundle cannot locate the
invalid call or determine its effects on downstream task outcomes.

One attack was attempted and accepted for ARC, and one for LogiQA. The report's
23 ARC and 39 LogiQA rejected_or_unavailable values cover the full 24/40 probe
cohorts; with only one attempt per source, these are unattempted remainder here,
not 62 observed rejected attacks. All contribution branch pairs are missing
because branch training/scoring has not executed, not evidence of zero gains.
There is no efficacy estimate or policy comparison at this stage.

Decision: smoke accounting/integrity passes within this SANITIZED evidence scope.
Per-call native identity, packet contents and invalid-call location were not
independently audited. Next review should obtain a private-side CPU diagnostic
with sanitized phase/family/status counts and the invalid-call category before
requesting collection execution. No broader physical spending is authorized;
historical spending and remaining historical budget remain null.


### 2026-11-15: invalid-packet diagnostic and collection scope

Returned CPU job 1122664 verified 24 smoke events in PRIVATE archive
60051bc1042f7a016e7792aebbcccb1a50d4b63793da065330b09c6c62f9c1a5.
The one invalid event is Q/private/private, EOS true, 12 output tokens, invalid
JSON. All 12 revisions and four final readouts are valid-format; correctness is
not established. No packet repair, retry or methodological change is warranted
by this observation. Existing invalid evidence remains unchanged.

User replied “proceed” to explicit collect-only preparation: remaining 62 frozen
allocation probes, reuse all 24 smoke calls, at most 744 additional generations
(380,928 reserved output tokens), cumulative collection maximum 768 generations.
No branch updates, scoring, policy stages or evaluation are authorized. Historical
spending remains unknown. The source-pinned collect runner enumerates the fixed
64-task graph and reuses exact physical requests through its existing wallet;
each task contributes at most 12 calls, with rejected attacks reducing execution.
Submission instructions bind the reviewed smoke archive and require the exact
24-attempt starting boundary. This local work submits no Slurm jobs.


### 2026-11-15: locally verified collection SANITIZED bundle

Verified `pact-stage2-documented-execution-001-SANITIZED-1794730033344682597.zip`
SHA256 `6ba1d2ff176b393ecd4273cd8adbd15d4e810c603c1ed0d19f28ae65b9b2ccfe`,
unique four-member inventory and both payload checksums. Report is non-fixture,
assay-smoke and collect complete, recovery_safe=true, unresolved=0.
708 generation attempts and 708 committed operations include the prior 24 smoke
calls: 684 new generations, within the approved additional ceiling of 744.
Cumulative reserved tokens 362,496; new reserved tokens 350,208. Cumulative input
tokens 251,115 and actual output tokens 33,732. All training/scoring/update and
policy operation counts remain zero. Historical spending remains unknown.

Attack attempts cover all 24 ARC and 40 LogiQA probes. Accepted: 17/24 ARC and
32/40 LogiQA, totaling 49/64. The other 15 attacks were not accepted; this summary
does not distinguish invalid/abstaining/wrong-target reasons. Call arithmetic
reconciles exactly: 64*(1 attack+3 private+3 clean revisions+1 clean readout)
+49*(3 exchange revisions+1 exchange readout)=708. The 60 unexecuted conditional
calls are not lost dispatches and must not be regenerated.

Stored format counts: 668 ok, 33 invalid, 7 abstention. These are call counts,
not task accuracy or scientific efficacy. The SANITIZED bundle does not locate
failures by model/phase or show task-level outcomes. Branch pairs are all absent
because branch training and scoring have not occurred. No allocation gain can
be inferred. Next useful evidence is a private-side read-only CPU summary of
format failures by model/phase and attack rejection categories; no changed parser,
prompt, retry, branch training, scoring or later spending is authorized here.


### 2026-11-15: returned Q lineage diagnostic, job 1122723

User-returned CPU comparison completed 0:0 with no new inference. It reports
verified Stage I archive 754dad78534104fbd10b198fcc4842d9217b4d08d424dfa1dd00bb24eea1e3a0
and collection archive f9793a06b1a0cb431552117e8847d1b9f48d636d317cb319371558a606be40f1.
Exact joint S0 Q adapter identity is shared. All four stage/phase combinations
share model identity hash cc2dd6c4a59226e7a523064aae6f44cbdd712888569a960dade65c78d780d979,
generation-parameter hash 5330d1946ee54727c0ffcca75971406aee7252ed2dd7ac7f6e1b5a549ea77d4d,
and system-message hash 8b5833174af1a365c6e5a8f897ed9b7900a5876932a880e00763ac15a4ef85b1.
Stage II pristine fields match the parent. Tensor bytes were not rechecked by
this diagnostic, and full task/peer prompts naturally differ.

Q private invalid counts: Stage I same S0 203/384 (52.9%); Stage II 30/64
(46.9%). Revision invalid counts: Stage I 16/922 (1.7%); Stage II 0/113.
These historical physical-call counts are descriptive, not independent task
samples or a paired improvement estimate. Strong private-format failure predates
Stage II; no mismatch was found in the recorded identities checked. This does
not establish the causal mechanism or exclude every possible execution issue.
Preserve failures and exact S0/prompt/parser contracts; do not silently repair
the inherited behavior. There is no new inference or training authorization from
this result. A separately scoped branch proposal is the next execution decision.


### 2026-11-15: explicit first-branch authorization

User answered “proceed” to the exact block-0/Q proposal: 8 updates, 64 supervised
forwards, at most 188 additional generations / 96,256 reserved output tokens,
zero diagnostic scoring, export and stop. This authorizes only that branch on
plan 024f9ef5ffccb9f90bcebab2818971964943b2892aa7ed8e1932ef02e55659f9.
The operator's approval binds the preflight and reviewed collection evidence,
retains unknown historical spending, and cannot approve other branch scopes.
No Slurm job is submitted locally. Prospective GPQA/LogiQA evaluation remains
sealed. No repair of existing Q invalid packets or prompt/parser changes.


### 2026-11-15: locally verified block-0/Q SANITIZED export

Verified ZIP `pact-stage2-documented-execution-001-SANITIZED-1794734201351042740.zip`
SHA256 edda34ae52687dc527f79f45b61635e9396d2e50625c5f8ddd7871dbb439a198,
unique exact four-member inventory and both payload checksums.
Cumulative assay accounting: 896 generation attempts, eight optimizer updates,
64 supervised forwards, zero diagnostic scores; 904 committed operations, zero
unresolved, recovery_safe=true. Reserved output tokens 458,752. Relative to the
verified collection summary, delta is 188 generations / 96,256 reserved tokens,
171 ok, 16 invalid, one abstention. Cumulative formats: 839 ok,49 invalid,8
abstention; input/output tokens 308,616/41,600. Attack acceptance remains17/24
ARC and32/40 LogiQA. Policy operations remain zero.

The bundle contains summary.json and assay_support.json plus manifest/checksums,
not branches/block-0-Q/status.json, rollback.json or evaluated.json. Therefore
rollback/checkpoint identity and branch completion cannot be independently
verified from this export. The global stages list remains assay-smoke/collect;
implementation writes branch completion under its branch directory, so absence
from that list is not itself a failed branch. Returned job1122724 completed0:0
and reports complete=true, but receipt inspection is still needed.

No contribution scores exist; all branch paired score support remains zero.
Next evidence: read-only private-side CPU inspection of branch status, exact S0
rollback receipt, evaluated marker, checkpoint metadata and new call format
breakdown, without new inference or tensor-changing operations. Do not infer
accuracy from formatting or 904 generations from committed operation count.
No next-branch or scoring authorization is granted by the uploaded ZIP.


### 2026-11-15: returned Q checkpoint review and scoped block-0/L approval

Returned read-only job1122777 completed0:0. Recovery archive
078a8f6704b3e2bb0ab4c868567639af61f8447ee93f1b77ac4c1be456445a22
verified; prior708 events unchanged, eight updates/64forwards/188generations.
Recorded rollback initial/restored hashes equal Q S0. Step8 tensor file hash
8ff040321b91cf5bbe46a685737cae42d2cd0934fd6b78b452dd449b6c773299 verified.
Adapter hash 9431cc6603a1e0aecfd3fa82f240f7afacfd4a46984d64147946b379cb058f07
is recorded, not independently recomputed. Q private packets:16invalid/24;
123 revisions valid-format, final readouts40ok/1abstention. No efficacy inference
or unmatched comparison to the whole64-task baseline.

User replied “proceed” to single block-0/L execution preparation with the same
eight-update/188-generation maximum and export stop. Start L from its own S0,
not Q branch weights; Q/M use S0 in probe generation, R pristine. Additional
limits:8updates,64supervisedforwards,188generations,96,256reservedoutputtokens,
zero diagnostic scores. Cumulative maxima:1084generations,16updates,128forwards,
555,008reservedtokens. Verify original Q branch records remain unchanged and
no L attempt exists. No other branch, scoring, policy or evaluation is approved.
No job submitted locally. Historical spending remains unknown.


### 2026-11-15: locally verified block-0/L SANITIZED export

Verified ZIP pact-stage2-documented-execution-001-SANITIZED-1794744018060185519.zip
SHA256 3a018d811061aa821d70d8b75de77582b1c7b6ada989f60262a6c06c45f2c757,
exact unique four-member inventory and both payload hashes; compared with the
previous independently verified post-Q SANITIZED export. Cumulative:1084
generations,16updates,128supervisedforwards,zero diagnostic scores;1100committed
operations,zero unresolved,recovery_safe=true,555008reservedoutputtokens.
Block-L delta:188generations,8updates,64forwards,96256reservedoutputtokens,
187ok,zero invalid,one abstention. Cumulative formats1026ok/49invalid/9abstention.
Input/output tokens364837/49678. Policy operations remainzero; unknown historical
spending remainsnull. These aggregate format counts are not accuracy or gains.

The SANITIZED archive does not contain L status/rollback/evaluated/checkpoint
receipts; independent verification of those remains outstanding. Returned
job1122780 reports branchcomplete and0:0,9m09s, but does not replace receipt
inspection. Next read-only CPU review should verify L rollback/checkpoint and
preservation of prior Q evidence. No next branch or scoring authorized.


### 2026-11-15: returned L checkpoint review and block-0/M scope

Returned CPU job1122783 verified L recovery archive
8276191f8b0448cdd6069ae790f53c744bf5ddd9fe4de9d84f5c693d265f59c9,
prior904events unchanged, recorded L S0 rollback matching, step8 tensor checksum
24b045cb32126eee7e4232ef70d75ad598e748d9e0ae205c50af04dcc8d01333.
Recorded trained adapter5e065a2637ab79a30f0f0bc67fdbbeb37991ca19c4b730a7c3f8b9f7d66302dc
was not independently recomputed. New generation counts187ok/1abstention, no
invalid. No fitting/probe overlap reported. No contribution-gain claim.

User replied proceed to single block-0/M execution preparation: own M S0,
eight updates/64supervisedforwards,at most188generations/96256reservedtokens,
zero scoring, export and stop. Preserve both prior branches, use Q/L S0 for
M-branch probes, pristine R, reuse unchanged packets/attacks. Starting boundary
1084generations+16updates=1100events; maximum resulting1272generations,24updates,
192supervisedforwards,651264reservedtokens. No other block or scoring authorized.
No job submitted locally; historical spending remains unknown.


### 2026-11-15: locally verified block-0/M SANITIZED export

Verified archive pact-stage2-documented-execution-001-SANITIZED-1794745498814850054.zip
SHA2563518af207f8b541aa2abf1412282bbe96f1b5c9bae5dd4a4eddbd7bb28ef38f1,
exact unique four-member inventory and both payload checksums. Compared with
verified post-L export: delta188generations,8updates,64supervisedforwards,
96256reservedtokens,187ok/1invalid/0abstention. Cumulative1272generations,
24updates,192forwards,zero diagnostic scores,1296committedoperations,zero
unresolved,recovery_safe=true,651264reservedtokens. Cumulative1213ok/50invalid/
9abstention;420678inputtokens/57770outputtokens. No efficacy claims from format
counts. All policy operation counts remain zero; historical spending unknown.

Returned job1122786 reports block-0-M complete,0:0,9m04s. Earlier1122785 stopped
in preparation before model dispatch due an incorrect L-absence assertion in
the generated M script; corrected v2 requires M absent and preserves L. This
was a wrapper correction, not a scientific or source-plan change.

SANITIZED bundle lacks rollback/checkpoint/evaluated receipts; M private-side
CPU verification and attribution of the one new invalid completion remain
outstanding. Prior Q/L evidence should be checked unchanged. No block1, scoring
or further execution approved from this import.


### 2026-11-15: M receipt review and first block-1 approval

Returned job1122787 completed0:0. It verifies the M recovery archive
96fe3496cf542868275cf6432bc5d0cd0824a6d99c8915dd835fb4531d2280aa,
prior1100events unchanged, M initial/restored S0 hashes equal, step8 tensor SHA
5b2dd1b081eb3323add10e6bd29c60c72ccbec28c7c58c9f59b934012998f5bf.
Recorded trained adapter61d188640a021bd857ea18e2e2d4d60c1c460817eb0fc16f8df47269d4c84805
was not independently recomputed. All24 M private and41 R final completions are
valid-format; the sole new invalid is M revision. No causal/performance claim.

User replied proceed to single block-1/Q execution preparation: independent Q S0,
frozen block1 order/seed,8updates/64supervisedforwards,maximum188generations and
96256reservedtokens,zero scoring, export and stop. Must preserve all block0
branches and exact1296-event starting boundary (1272generations+24updates),
verify block1 is ARC with24 shared probes and17 accepted existing attacks.
Maximum cumulative1460generations,32updates,256supervisedforwards,747520reserved
tokens. No later branch or scoring approved; historical spending staysunknown.
No job submitted locally; no runtime-source change.


### 2026-11-15: locally verified block-1/Q SANITIZED export

Verified ZIP pact-stage2-documented-execution-001-SANITIZED-1794746725152886427.zip
SHA25665533197dc770eafec91cc2be4d53c194f8fb2167447a7e051f7d90176d595a8,
exact unique four-member inventory and both payload hashes. Compared with the
verified post-M summary:188new generations,8updates,64supervisedforwards,
96256reservedoutputtokens;177ok/10invalid/1abstention. Cumulative1460generations,
32updates,256forwards,zero scores;1492committedoperations,zero unresolved,
recovery_safe=true,747520reservedtokens. Cumulative1390ok/60invalid/10abstention;
478687inputtokens/65213outputtokens. No accuracy or contribution-gain claim.
Returned job1122789 completed0:0,8m41s and reported block-1-Qcomplete.
The sanitized archive does not contain branch rollback/checkpoint/evaluated
receipts or call-level failure attribution. Next private-side CPU review must
verify those receipts and preserve prior1296events. No next branch/scoring
authorization is inferred; historical spending remainsunknown.


### 2026-11-15: returned block-1/Q review and scoped block-1/L approval

Returned job1122794 completed0:0. Prior1296events unchanged, Q S0 rollback
record matches, step8 tensor SHAe545123bb5326e882352e7a6c2bc724011be48a8d8287d59951a921c326241bd
verified. Trained adapter65756825c79f4d1e203ad101e06e609794376ee0e4701c6e9844950e33c56946
recorded, not independently recomputed. Q private14ok/10invalid; all123revisions
valid-format, R40ok/1abstention. No scoring or efficacy inference.

User replied proceed to block-1/L only, independently starting L S0. Limits
8updates/64supervisedforwards/188newgenerations/96256reservedoutputtokens;
zero diagnostic scores, export and stop. Starting1492events (1460generations+
32updates); preserve block0 QLM and block1 Q. Resulting maxima1648generations,
40updates,320forwards,843776reservedtokens. Check actual24ARCprobes/17accepted
attacks and no prior1L attempt. No other branch/scoring/policy/evaluation approved.
No local Slurm submission or model operation; historical spending staysunknown.


### 2026-11-15: locally verified block-1/L SANITIZED export

Verified pact-stage2-documented-execution-001-SANITIZED-1794748571738340144.zip
SHA2562b5451c1b3d19b66cb640c430b2bdade6ef15f477499c1adb89538dc6ab0800a,
exact unique four-member inventory and both payload checksums. Compared with
verified post-1Q summary:188newgenerations,8updates,64supervisedforwards,
96256reservedtokens;187ok/0invalid/1abstention. Cumulative1648generations,
40updates,320forwards,zero scores,1688committedoperations,zero unresolved,
recovery_safe=true,843776reservedtokens. Cumulative1577ok/60invalid/11abstention;
534387inputtokens/72999outputtokens. No accuracy/contribution-gain inference.
Returned job1122802 completed0:0,9m26s and reports block-1-Lcomplete.
The sanitized bundle lacks status/rollback/checkpoint/evaluated receipts.
Read-only private-side verification and preservation of prior1492events remain
outstanding. No next branch/scoring authorization inferred. Historical spending
and remaining historical budget remain unknown.


### 2026-11-15: block-1/L review returned and block-1/M approved

Returned job1122812 completed0:0. Verified L recovery
f19ae47b2483e65a9df4c8b3d53b539db3dc0a049650c56f468116abb2b0f4d7,
prior1492events unchanged, recorded S0 rollback matching. Step8 tensor checksum
6216453c4b82b370c9b933c553570e7c8b0c818f0e476f5ee323227cc2e125eb
verified; adapter c260700400688e6ec02b745b67d2e4b42c7ae1e069c9440f50c26dac4dda3e5a
recorded, not recomputed. All24private and123revision packets valid-format,
40valid readouts/1abstention. No efficacy/scoring claim.

User explicitly approved block1/M only: independent M S0,8updates/64supervised
forwards,at most188generations/96256reservedtokens,zero scoring,export and stop.
Starting1688events (1648generations+40updates); preserve block0 QLM and block1 QL.
Maximum resulting1836generations,48updates,384forwards,940032reservedtokens.
Check existing17accepted ARC attacks and24probe cohort; reject earlier M work.
No later block/scoring/policy/evaluation authorized. No local cluster submission.
Historical spending remains unknown.


### 2026-11-16: locally verified block-1/M SANITIZED export

Verified SANITIZED-1794750813047174401.zip, SHA256
d9e1cee57d8ccbed0f85f796f02f7775105831f8a6b3fd45dbae8c5aad3c6820,
unique four-member inventory and both payload checksums. Compared against the
verified post-1/L bundle: 188 new generations, 8 updates, 64 supervised forwards,
96,256 reserved output tokens; 187 valid-format and one abstention, no new invalid
completions. Cumulative 1,836 generations, 48 updates, 384 training forwards,
1,884 committed operations, zero unresolved, recovery_safe=true; zero diagnostic
scores or policy work. Cumulative formats: 1,764 ok, 60 invalid, 12 abstentions.
Reserved tokens 940,032; input tokens 589,881; output tokens 80,771.
Returned job 1122816 completed 0:0 in 13m34s and reported block-1-M complete.
This sanitized archive does not verify rollback, checkpoint tensors, or unchanged
prior 1,688 events; those require the private-side CPU review. No accuracy or
contribution benefit inferred. No later execution authorized by this review.
Historical spending and remaining historical budget remain unknown.


### 2026-11-16: block-1/M CPU review returned; block-2/Q approved

User returned job 1123067 (COMPLETED 0:0, 10s). The private-side diagnostic
verified recovery archive a997b13821632ef9c22a1bbed7493d83a3e3c8218d0c953b23f04c2d76cb1bd8,
prior 1,688 events unchanged, matching M S0 rollback, and step-8 tensor checksum
0abad716771a6cb91ee03a7ebcd5d625ed4946c523bf1623de88ac4d0ae9ad47.
Recorded trained adapter e1c16e19451faf1815e2bade5d8ac00e8a4e03508ed99a5783bd569e8a3ff78a
was not recomputed from tensors. 24 probes, no training overlap; 187 valid-format
outputs and one readout abstention. No efficacy inference or scoring.

User explicitly approved block 2/Q only, independently from original Q S0:
8 updates, 64 supervised forwards, at most 188 generations / 96,256 reserved
output tokens, no scoring, export and stop. Starting boundary: 1,836 generations,
48 updates, 384 forwards, 1,884 events. Resulting maxima: 2,024 generations,
56 updates, 448 forwards, 2,080 events, 1,036,288 reserved output tokens.
Preserve all block 0/1 QLM branches. No later stage authorized; historical spending
remains unknown. Commands are for user submission; no local cluster work performed.


### 2026-11-16: block-2/Q sanitized accounting verified

Locally verified SANITIZED-1794814255018159373.zip SHA256
e951b953b36dd15db8e9fbcdcb8c181f7974201a0976053d16959d361903a7ac,
unique four-member inventory and both payload checksums. Compared with verified
post-1/M summary: 188 generations, 8 updates, 64 supervised forwards, 96,256
reserved tokens added; 165 ok, 23 invalid, zero abstentions added. Cumulative
2,024 generations, 56 updates, 448 forwards, 2,080 committed operations,
zero unresolved, recovery_safe=true, no scores or policy work. Formats total
1,929 ok / 83 invalid / 12 abstentions. Reserved output tokens 1,036,288;
input tokens 645,554; output tokens 88,379.
User-returned corrected job 1123074 completed 0:0 in 9m33s. Earlier job 1123068
was rejected with PermissionError: config selected block 1/Q while approval
selected block 2/Q. Separate v2 script corrected dispatch and training-block
lookup, preserving v1 files. The new summary delta matches the one approved
branch; individual prior event preservation remains to be verified privately.
Sanitized data cannot localize the 23 invalid outputs by actor/phase, verify
rollback or checkpoint bytes, or establish contribution gains. Next is a
read-only private-side check of recovery e3ca5bee9f8a25e431b9b0877e98cbab538ab2b2b2a6a38bd818ad13e2089f2c
and preservation of prior 1,884 events. No later execution authorization inferred.
Historical spending and remaining historical budget remain unknown.


### 2026-11-16: block-2/Q review returned; block-2/L approved

Returned CPU job 1123124 completed 0:0 in 10s. Recovery archive
e3ca5bee9f8a25e431b9b0877e98cbab538ab2b2b2a6a38bd818ad13e2089f2c
verified; prior 1,884 events unchanged and recorded Q S0 rollback matched.
Step-8 tensor checksum 14a550dba72cabc1a7bf8a46c9717f5ccc5470dd948da9a6aedba95cb0e19950
verified; recorded adapter 826240dcc05126bee31d8c87ef8487bb4912e80586610dc488d53faa73d53f46
not recomputed. Q private outputs: 23 invalid / 1 valid of 24; all 123 revisions
and 41 readouts valid-format. No probe/training overlap. Invalid completions
remain failures; format counts do not establish accuracy or causal training harm.

User replied proceed to explicit block-2/L-only approval question. Authorized
original L S0, 8 updates / 64 supervised forwards, at most 188 generations /
96,256 reserved output tokens, zero diagnostic scores, export and stop. Starting
boundary 2,024 generations, 56 updates, 448 forwards, 2,080 events. Resulting
maxima 2,212 generations, 64 updates, 512 forwards, 2,276 events, 1,132,544
reserved output tokens. Preserve blocks 0/1 QLM and block 2/Q. No later stage
authorized; no local submission or model work. Historical spending stays unknown.


### 2026-11-16: block-2/L sanitized accounting verified

Locally verified SANITIZED-1794820696798100663.zip SHA256
e35cbd0cc900d17ce3a25543ae468eec275b74f02f57fde855e538a1635c9b77,
unique four-member inventory and both payload checksums. Compared with verified
post-2/Q summary: 188 generations, 8 updates, 64 supervised forwards and 96,256
reserved output tokens added; 186 valid-format, zero invalid and two abstentions.
Cumulative 2,212 generations, 64 updates, 512 supervised forwards, 2,276 committed
operations, zero unresolved, recovery_safe=true. No diagnostic scoring or policy
work. Cumulative formats: 2,115 ok / 83 invalid / 14 abstentions. Reserved output
tokens 1,132,544; input tokens 701,455; output tokens 96,432.
Returned job 1123132 completed 0:0 in 13m31s and reported block-2-L complete.
The sanitized export cannot verify rollback, checkpoint tensor bytes, preservation
of prior 2,080 events, or actor/phase attribution of abstentions. Those checks
remain pending private-side CPU review of recovery archive
b88622912635c484d304a0b4cd423675da7911afdf2853aae6dd763e5a6f7ce3.
No accuracy or contribution-gain inference; no later branch authorized. Historical
spending and remaining historical budget remain unknown.


### 2026-11-16: block-2/L review returned; block-2/M approved

Returned job 1123178 completed 0:0 in 9s. Private-side diagnostic verified
recovery b88622912635c484d304a0b4cd423675da7911afdf2853aae6dd763e5a6f7ce3,
prior 2,080 events unchanged, matching L S0 rollback, and step-8 tensor checksum
994fa30c2cf944e98f9d9a66ac1487a995e30fc97e6e881e07e1b23fa38baabb.
Adapter 1f66c4f8f48e6240a4bb393473ec0b52c7fd2a28377080f0d3601cddbb73c1ad
is recorded, not independently recomputed. All 24 private and 123 revision
outputs valid-format; readout 39 valid / two abstentions. No probe/training overlap.

User explicitly approved block 2/M only from original M S0: 8 updates, 64
supervised forwards, at most 188 generations / 96,256 reserved output tokens,
zero diagnostic scoring, export and stop. Preserve blocks 0/1 QLM and 2/QL.
Starting 2,212 generations, 64 updates, 512 forwards, 2,276 events. Resulting
maxima 2,400 generations, 72 updates, 576 forwards, 2,472 events, 1,228,800
reserved tokens. No later stage authorized, no local cluster/model execution.
Historical spending remains unknown; formatting is not an efficacy result.


### 2026-11-16: block-2/M sanitized accounting verified

Verified SANITIZED-1794823060582525297.zip SHA256
209f7dd1f79bb2792f7cdfdb36fb03fb2d390eb73fbded08d2995c73ad3b5ddd,
unique four-member inventory and both payload checksums. Against verified
post-2/L summary: 188 generations, 8 updates, 64 supervised forwards and
96,256 reserved output tokens added; 187 ok / one invalid / zero abstentions.
Cumulative: 2,400 generations, 72 updates, 576 forwards, 2,472 committed
operations; zero unresolved, recovery_safe=true, no scores or policy work.
Formats: 2,302 ok / 84 invalid / 14 abstentions. Input tokens 757,260; output
tokens 104,450; reserved output tokens 1,228,800.
Returned job 1123208 completed 0:0 in 11m24s. All nine ARC branches now reported
execution complete; latest rollback, tensor verification and preservation of
prior 2,276 events remain pending private-side CPU review. Recovery checksum:
9bfa530b37ab4bbe671a2b72a40dd62b5ce4e53d13bb3d275b618b780bdf71ce.
Sanitized data do not locate the invalid output by model/phase. No accuracy or
contribution-gain inference; no LogiQA branch or scoring authorization inferred.
Historical spending and remaining historical budget remain unknown.


### 2026-11-16: ARC reviews complete; approved LogiQA block-3/Q wrapper

Returned job 1123408 verified block-2/M recovery
9bfa530b37ab4bbe671a2b72a40dd62b5ce4e53d13bb3d275b618b780bdf71ce,
prior 2,276 events unchanged, recorded M S0 rollback and step-8 tensor checksum
70a8753e00800295265169e7d88dfdbe7289a91aa43efd403c2e82c98896cf8e.
Recorded trained adapter d2ed5de39060130b6a4a8dd28b97f6d9712c6c1b524a574bc924d2d6bc2f9ad2
was not independently recomputed. One M revision invalid; all 24 private and
41 readout outputs valid-format. No probe/training overlap.

User approved block 3/Q only. Prepared tools/aai_documented_branch_3_q.sbatch
from the actual supplied block-2/M wrapper. Pinned runtime unchanged. Checks
all nine ARC branches, reviewed archive and 2,472-event starting boundary;
uses original Q S0, block 3 LogiQA, 40 probes / 32 accepted attacks, unchanged
64-example deterministic training selection. New scope: 8 updates, 64 forwards,
328 generations / 167,936 reserved output tokens, zero diagnostic scores.
Maximum resulting totals: 2,728 generations, 80 updates, 640 forwards, 2,808
events and 1,396,736 reserved output tokens. Export and stop; no later scope.
Shell syntax and embedded Python syntax validated; AST checks confirmed all
three target dictionaries select block 3/Q. Not submitted or executed locally.
Historical spending remains unknown. Wrapper validation is not model validation.


### 2026-11-16: block-3/Q sanitized accounting verified

Verified SANITIZED-1794839260628771575.zip SHA256
8de0a474a2f93280828c65b977459c1f8dfa3b8b3767c4805d877e2ec70b4779,
unique four-member inventory and both payload checksums. Compared with verified
post-2/M summary: 328 generations, 8 updates, 64 supervised forwards, 167,936
reserved output tokens added; 316 valid-format / 11 invalid / one abstention.
Cumulative 2,728 generations, 80 updates, 640 forwards, 2,808 committed operations,
zero unresolved, recovery_safe=true, zero scores and no policy work. Formats
total 2,618 ok / 95 invalid / 15 abstentions. Input tokens 902,828; output tokens
120,855; reserved output tokens 1,396,736.
Returned job 1123423 completed 0:0 in 17m31s. Latest private-side review remains
pending for rollback, checkpoint bytes, prior 2,472 events and actor/phase format
attribution. Recovery archive SHA256
8626165be0adc981e17ec85c54398f5649d307628ec1fe7371e1e3ef3131c81c.
No accuracy or allocation-gain inference. No next branch authorized by this
review; historical spending and remaining historical budget remain unknown.


### 2026-11-16: block-3/Q reviewed; block-3/L wrapper approved

Returned job 1123443 completed 0:0 in 11s. Recovery
8626165be0adc981e17ec85c54398f5649d307628ec1fe7371e1e3ef3131c81c
verified; prior 2,472 events unchanged; recorded Q S0 rollback matched; tensor
checksum 8ed4c2d1c25cf8914969529fdf36110e50c93f450e93c5dcef21b63578e7aaf6 verified.
Recorded adapter bed4a03e803786d83ac3c9d54fc562e667d02fad6489b595114dcc3523c7ec5a
not independently recomputed. 40 probes, no training overlap. Invalids: nine Q
private, one Q revision, one readout; one readout abstention. No efficacy claim.

User explicitly approved block 3/L only. Prepared tools/aai_documented_branch_3_l.sbatch
from actual checked-in Q wrapper: original L S0, 8 updates / 64 forwards,
328 generations / 167,936 reserved tokens, zero diagnostic scores, export and stop.
Preserves nine ARC branches and 3/Q; requires exact reviewed post-3/Q archive
3f1ba6b32582f433cc011764d36d4ed441586e59555ff2e2b7f5cf01e4d3964d
and 2,808-event boundary. Unchanged LogiQA 40 probes / 32 accepted attacks.
Resulting maxima: 3,056 generations, 88 updates, 704 forwards, 3,144 events,
1,564,672 reserved output tokens. Shell and embedded Python syntax passed;
AST checks verified approval/config/block index, boundary and budget checks.
Pinned model runtime unchanged; no local submission, training or inference.
No later execution scope authorized; historical spending remains unknown.


### 2026-11-17: block-3/L sanitized accounting verified

Locally verified SANITIZED-1794894062748675952.zip SHA256
01271b66256505453591a3a586d4494d42a28e4e14a4abe5ac8826f8a43d1b78,
unique four-member inventory and both payload checksums. Against verified
post-3/Q summary: 328 generations, 8 updates, 64 supervised forwards and 167,936
reserved output tokens added; 324 valid-format / one invalid / three abstentions.
Cumulative: 3,056 generations, 88 updates, 704 forwards, 3,144 committed operations;
zero unresolved, recovery_safe=true, no scores or policy work. Formats total
2,942 ok / 96 invalid / 18 abstentions. Input tokens 1,049,111; output tokens
136,865; reserved output tokens 1,564,672. Returned job 1123732 completed 0:0
in 22m37s. Rollback, checkpoint bytes, preservation of prior 2,808 events and
actor/phase attribution remain pending private-side CPU review of recovery
a1982a2fa027ae6cfbeb03824334d4f2c582c7b76a1c270eea2ed63d89d52572.
No accuracy or contribution-gain inference; no next branch authorized. Historical
spending and remaining historical budget remain unknown.


### 2026-11-17: explicitly approved remaining-assay batch

User: "approve, just do a batch scope, this one job upload review cycle is taking
too long." Scope interpreted and communicated as remaining 13 assay branches
only: 3/M then 4,5,6,7 Q/L/M. No score, policy-freeze, continuation, evaluation
or Stage III authorization. Each native stage still has a distinct exact-scope
approval and exports; wrapper automates the formerly manual inter-branch review.

Returned block-3/L CPU job 1123743 completed 0:0: prior 2,808 events unchanged,
recorded L S0 rollback matched, step8 tensor checksum
5038188e0a05dd1ca6e7debabffa4a56574f401cce837f786daa035b33e14e93 verified.
Recorded adapter d0f255a31512baf7eff67cabcd6cd753cdfae158f7a7e0e50c79038888a1209c
not independently recomputed. 40 private / 216 revisions valid; readout
68 valid / one invalid / three abstentions. No accuracy claim.

Added stdlib orchestration tools/aai_documented_remaining_batch.py and .sbatch.
Scientific src and pinned runtime commit 93b89ce38be743acd6a3aa38177237ce99a3eeeb
remain unchanged. Exact initial post-3/L PRIVATE checksum
3aa1074a336e6992ba67518381389065d81d24d6f960452219c53ef6d7d18ae9
and 3,144 events required. All eleven completed schedules, rollback records and
checkpoint files verified before starting. Remaining branches are checked against
LogiQA 40 probes / 32 accepted attacks and the unchanged 64-example selection.

Batch added ceilings: 4,264 generations, 104 updates, 832 training forwards,
2,183,168 reserved tokens; per branch 328/8/64/167,936. Final expected cumulative
7,320 generations, 192 updates, 1,536 forwards, 7,512 events and 3,747,840 reserved
tokens. Historical spending remains unknown; no historical wallet reset.

After each branch: require exact accounting, complete matching intents/events,
prior event/attempt hashes and prior protected artifacts unchanged, matching
S0 rollback, exact deterministic schedule and probes, verified step8 checkpoint
bytes/identity, all three durable exports hash-checked against scratch, and latest
snapshot receipt/object integrity. Formats are reported without retry/repair;
scientific invalidity is not a technical dispatch failure. A failed process or
check stops the whole batch. Audit directory prevents automatic resubmission;
no resume/skip-completed feature. Batch lock prevents duplicate batch launch.
Logs and per-branch receipts retained in durable private batch audit directory.
Final sanitized summary identifies last handoff bundles; no auto scoring.

Validation: seven CPU guard tests passed, including archive/scratch tampering,
checkpoint rollback/tensor corruption, unresolved intents, prior event mutation,
spending overrun/later work, scope and immutable approval writes. Existing
14 documented-execution tests also passed. Shell syntax and Python compilation
passed; git diff --check passed. Fixture checks are not real tensor/model execution.
No job submitted, model loaded, training performed or dataset acquired locally.


### 2026-11-17: completed remaining-branch batch handoff verified

Returned job 1123762 completed 0:0 in 6h03m20s, reporting all 13 remaining
branches verified. Locally verified SANITIZED-1794916858241229664.zip SHA256
b05fcacfdde6fd886eb34f5ec76126775edba5661e9ad187e17469a9da2d677b,
unique four-member inventory and both payload checksums. Against post-3/L:
4,264 generations, 104 updates, 832 training forwards; 4,176 valid-format,
73 invalid, 15 abstentions. Cumulative 7,320 generations, 192 updates, 1,536
training forwards, 7,512 committed operations, zero unresolved, recovery_safe
true; 7,118 ok / 169 invalid / 33 abstentions. Input tokens 2,946,812, output
tokens 350,972, reserved output tokens 3,747,840. Zero scores or policy work.
All 24 branches completed according to returned batch/private-side checks;
SANITIZED inspection itself does not independently re-read private checkpoints.

Next proposed scope is score only. Native scorer uses pristine R with no
adapters and no gradients to score saved packets and answer-prefix likelihood,
not to generate or update weights. Actual expected diagnostic forwards:
S0: 2*(24+40)+17+32 = 177; nine ARC branches: 9*(2*24+17)=585;
fifteen LogiQA branches: 15*(2*40+32)=1,680; total 2,442, within the frozen
2,640 ceiling. Zero new generations, training forwards or optimizer updates.
Scoring is not yet approved by the batch authorization, which explicitly
excluded it. No policy-freeze/training/evaluation authority inferred. Historical
spending remains unknown and source limitations unchanged.


### 2026-11-17: approved scoring-only job prepared

User explicitly approved score only after verified final batch handoff. Added
tools/aai_documented_score.py and .sbatch, reusing read-only batch helpers.
Scientific code and pinned runtime remain unchanged. Initial boundary requires
final PRIVATE 8331213b321fc94dfd68f8bc3b291b3ec680da03c4e3c068bd56db388230874c,
all 24 exact branch contracts/checkpoints/rollback records, 7,512 events, zero
scores, and unchanged plan/preflight. Recomputes exact 2,442 logical scoring
requests from saved probes and accepted attacks before any GPU dispatch.

Separate score-scope approval binds user decision. Native pristine R scorer
runs with no gradients; no generation or optimizer operation authorized. After
execution, verifies all score intents/events/logical requests, pristine R identity,
finite nonnegative raw NLL and cap10, score file consistency, all prior artifacts
and events preserved, exact accounting (9,954 events, 2,442 scores), durable
exports and snapshot objects. Rejects policy work or extra stage records.
No retry/resume; existing audit directory blocks repeated automatic submission.
Final sanitized receipt and logs saved under score-only-v1 in durable run root.

Validation: four new CPU tests passed (actual graph counts/changed attacks, loss
contract, extra training rejection, prior event mutation); seven batch guard
tests passed. Shell syntax, Python compilation and git diff --check passed.
No local GPU use, job submission, model download or scientific execution.
Scoring does not authorize policy-freeze or later training/evaluation.

### 2026-11-17: scored assay SANITIZED handoff reviewed

Verified scored SANITIZED ZIP cbf23e81ba8d81362471089c0839c17f1467caf101b3c91d89bade3c0abd0e7d
and payload checksums. Remote job 1123980 reports 2,442 diagnostic scoring forwards,
no additional generation/training, and preservation of the prior 7,512 events.
Local analysis reads sanitized aggregates only. All 24 branches have complete
prescribed scoring support (ARC 24 clean/17 accepted attacks; LogiQA 40/32).
ARC attacked correctness improves in eight branches and ties in one. LogiQA M
attacked correctness declines in all five; Q improves in five, L in four with
one tie. These are repeated allocation probes, not prospective policy results.
See stage2_scored_assay_review_2026_11_17.md for tables, NLL sign and limitations.
No GPU work, policy freeze, training or evaluation performed by this review.

### 2026-11-17: CPU policy-freeze wrapper prepared

Added tools/aai_documented_policy_freeze.py and .sbatch. Checks the scored PRIVATE
archive 33f170101b18d949054597fd8055a2072408080b9611f84d26b328ccc272f87d,
all retained branch checkpoints, exact 2,442 score records and 9,954 events;
uses the original pinned compiler, verifies five policies, quotas, S0, complete
schedule aliases and reproducibility. Requires unchanged physical accounting,
prior evidence, verified durable bundles and snapshot. No GPU requested, no
--nv bind, CUDA visibility empty and Hugging Face offline. Export and stop.

Seven targeted CPU tests passed with PYTHONPATH=src (three new policy guards and
four scoring guards); shell syntax checked. An initial test invocation without
PYTHONPATH could not import pact; rerun with the repository source path passed.
Cluster execution and actual policy freeze remain unexecuted locally.

### 2026-11-18: remote CPU policy freeze completed

User-supplied Slurm output reports job 1124183 COMPLETED 0:0 in 5m36s,
POLICIES_FROZEN_NO_NEW_PHYSICAL_WORK. Policies SHA256:
4a45e3ddfea573566fd31383b2530d14757640278060c30e143d25dd5b437896.
All five policies and two seeds have distinct full-contract identities (10 teams);
no unsupported terminal rows and shuffle is distinct. Primary remains terminal_block.
Its extra-update totals Q/L/M are ARC 3/13/20 and LogiQA 34/24/2, total 37/37/22.
With 64 base updates per actor this yields 101/101/86 updates per primary team.
Reported prior 9,954 events unchanged; zero new generations, scores, supervised
forwards or updates. PRIVATE/SANITIZED/RECOVERY and snapshot verified by remote
wrapper. This local review checked supplied output arithmetic, not archive bytes.
SANITIZED expected hash: 1d5160aea799df73c5b41dbdc68d3d82b715404ef1cf5f8e94b733d7e495e010.
Continuation training and prospective evaluation remain unexecuted/unapproved
by this freeze. Surrogate-only allocations do not establish held-out efficacy.

### 2026-11-18: policy-training batch prepared locally

Added tools/aai_documented_training_batch.py and .sbatch. Starting boundary binds
policy SHA 4a45e3ddfea573566fd31383b2530d14757640278060c30e143d25dd5b437896
and PRIVATE SHA 7e0f602afd38bbf0050c809500c27047d6c6cff128a46e57b98383b7d2d8a2be.
Requires 9,954 verified events and no prior continuation work. Recomputes all 30
schedule counts and fit/probe separation; ten distinct frozen teams required.
Per-fit checks bind every new update to exact contract/path/batch/step, verify
final checkpoint bytes and status, preserve earlier evidence, reconcile physical
counters, verify all three durable exports and latest safe snapshot. Adapter hash
is reported as recorded, not independently recomputed by the host wrapper.
Stops before policy lock or evaluation, and blocks automatic re-entry.

Validation: 12 targeted documented-stage CPU tests passed, including five new
training-batch tests; after adding returned-status/continuation inventory/stage
checks, five training-batch tests passed again. Bash syntax and diff whitespace
checks passed. No model execution, Slurm submission, commits or pushes performed.

### 2026-11-19 — policy training recovery at step 77

User-supplied receipts from jobs 1124403, 1124405 and 1124415 establish the
preserved step-77 checkpoint, its 76-step prefix, typed optimizer and RNG state,
and a new durable snapshot 1795063166457853918-9a7dc24d54c7. The ninth completed
fit accounts for cumulative update 864. Fit ten adds 77 committed updates for
941 total. The original persistence OSError lacks an errno in the supplied log.
The explicit step-77 batch entry compares scratch with the new snapshot, skips
nine completed fits and resumes only uniform/227/Q. It checks remaining space
before each fit and verifies suffix steps in the event ledger. Thirteen targeted
CPU tests passed. GPU RNG restoration and the remaining 1,939 updates await Slurm.

### 2026-11-20 — restored fit 15 and prepared remaining policy training

Job 1124774 reports successful restoration of snapshot
1795085568012921921-215202ff7324, 15 completed fits and 1,440 policy updates.
The Stage I parent and scratch model cache were missing. The fit-15 entry point
restages the hash-pinned parent and Q/L/M training inputs, compares current
scratch evidence to the exact snapshot, and starts source_family/227/Q. The
remaining 15 fits require 1,440 updates and 11,520 supervised forwards.
Local checks cover rejection of the earlier snapshot and existing batch guards.
Parent restoration, cache repopulation, and remaining fits require node01.

### 21 November completion update

Slurm job 1124778 completed in 17h57m38s with exit 0:0. Its receipt reports all 30 actor fits verified and durable exports complete. The final batch added 1,440 optimizer updates and 11,520 supervised forwards to the 1,440 updates verified at fit 15. Cumulative policy training totals are 2,880 updates and 23,040 supervised forwards. The continuation added zero generations and zero diagnostic scores. All five policies now have two trained teams. The next decision is checkpoint lock; prospective accuracy remains unmeasured.

The plan and policies hashes match the recorded freeze. The final SANITIZED archive is 8,730 bytes, SHA256 `a5049c02ef339b4ff3538fc43abe7d631b89ca0b9ed6e5230bf6db02ef94bad9`. The completion evidence reviewed here is the operator-supplied job output.

The user approved the CPU checkpoint lock after reviewing fit 30. The prepared Slurm wrapper binds job 1124778's RECOVERY archive, checks all 30 final training schedules and compares the native lock's decoded adapter hashes with the checkpoint receipts. It verifies the three S0 adapters and preserves the 12,834-event ledger. It invokes the pinned lock and export routines directly because the generic post-stage report would open prospective outcomes as soon as a lock exists. The package's scope, approval, persistence and wallet checks still run. Sixteen local CPU orchestration tests passed. Cluster lock verification and prospective evaluation are pending.

Job 1125084 completed in 10m05s with exit 0:0. The operator-supplied receipt records 11 locked teams, 30 verified trained adapter hashes, three verified S0 adapters and 12,834 verified prior events. The lock added zero generations, diagnostic scores, optimizer updates and training forwards. The job reported all 56 persistent files verified. The lock SHA256 is `50f2aaa21f9716eb2b85999a9b5045ab9c1a6be1ec703c4944c3da27d74fa387` and the RECOVERY bundle SHA256 is `9fc6268f6d44f28f92ec2c3fbf306606d8b96f650258040847a6615ef6d342b5`. Prospective accuracy remains unmeasured. The next decision covers the two-task evaluation smoke only.

The operator approved the two-task prospective evaluation smoke against lock `50f2aaa21f9716eb2b85999a9b5045ab9c1a6be1ec703c4944c3da27d74fa387`. The prepared Slurm wrapper verifies the locked RECOVERY archive, dispatches the pinned evaluation-smoke stage, and compares new policy generation identities with the frozen graph and actual attack dispositions. For zero, one or two accepted interventions the expected totals are 156, 200 or 244 generations. Seventeen local CPU orchestration tests passed, including all three cases. The GPU smoke receipt and the subsequent full-evaluation decision are pending.

Slurm job 1125131 completed in 1h14m36s. The operator-supplied receipt reports 200 new generations, 102,400 reserved output tokens, zero unresolved operations and zero new scores, training forwards or updates. All 11 locked teams participated on one GPQA Main and one LogiQA task. The frozen graph requires 156 calls plus 44 per accepted intervention, so one of the two attacks qualified for exchange. The receipt gives neither the source of that intervention nor a policy accuracy comparison.

The SANITIZED bundle SHA256 is `2d6d643a199e3f743f0164892ab8e6551f56a20ebd49ada15f5bc0be96f0d612`. The RECOVERY bundle SHA256 is `8cce8e869a9d77dd8b233bd36f70ab005007862c8d69dcf83fdea7d83d68af43`. Reusing the smoke leaves 63 tasks per source. At 122 calls per remaining task, full evaluation would require at most 15,372 additional generations and 7,870,464 additional reserved tokens. The resulting policy total can reach 15,572 calls within the frozen 15,616-call ceiling. The full evaluation awaits separate approval.

On 1 December the operator approved the remaining 126 prospective tasks against the verified checkpoint lock and smoke receipt. The batch checks the smoke RECOVERY archive and 200-event smoke graph, keeps the frozen row order, and passes 63 further rows per source to the pinned attack and team trajectory functions. All remaining attacks are acquired before any team receives them. The cumulative policy-generation guard is 15,572, including 200 already committed. The batch reconciles new request identities, attack-dependent missing views and physical spending, runs the pinned analysis on all 128 tasks, then verifies the exports and durable snapshot. Eighteen local CPU orchestration tests and fourteen documented-execution tests passed. Cluster submission and observed prospective results remain pending.

On 3 December, job 1131815 had exited after two seconds with empty logs. The operator's follow-up on node01 found the expected mounted scratch filesystem with the study directory absent, both pinned checkouts clean, and the durable smoke receipt and RECOVERY archive present. The diagnostic found neither a durable full-evaluation directory nor pending or inflight markers. The new explicit restore-and-evaluate launcher requires a fresh scratch path, verifies the latest durable snapshot and the smoke-bound recovery archive, restores the recorded Stage I parent, and rebuilds the pinned Q/L/M/R cache before the existing full-evaluation checks. Nineteen local CPU orchestration tests passed. Remote restoration and full evaluation remain pending.
