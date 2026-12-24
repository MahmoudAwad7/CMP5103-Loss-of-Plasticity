# Checkpoint adaptation under common SGD

**CBP-trained weights adapted faster than BP-trained weights after both were switched to ordinary SGD.** The paired CBP-history advantage in normalized held-out accuracy AUC was **7.55 ± 1.11 percentage points** across three seed pairs. Every pair showed a positive advantage. CBP history and fresh initialization had similar final accuracy on these probes.

![Held-out accuracy and cross-entropy at five update budgets. BP history adapts more slowly than CBP history and the fresh reference. All conditions train with ordinary SGD. Bands show one sample standard deviation across three seeds.](results/figures/adaptation_across_seeds.png)

Each curve averages the three new permutations within each seed before averaging across seeds. Bands show ±1 sample standard deviation of the three seed means. Markers indicate the measured checkpoints. [Vector figure](results/figures/adaptation_across_seeds.svg) · [Seed 1](results/figures/adaptation_seed_1.png) · [Seed 2](results/figures/adaptation_seed_2.png) · [Seed 3](results/figures/adaptation_seed_3.png)

## What changed in the extension

The [main experiment](../../results/README.md) measured pre-update accuracy while BP and CBP were learning with their respective methods. Here, only the starting weights varied. For each of three seed bundles and three unseen full pixel permutations, the starts were the final task-150 BP weights, final task-150 CBP weights, and original seed-matched fresh weights. Each branch used the same 20,000 training examples in the same order, batch-one SGD at learning rate 0.003, zero momentum, zero weight decay, and no neuron renewal. The official 10,000-image MNIST test split was evaluated at 0, 1,000, 5,000, 10,000, and 20,000 updates. [Frozen protocol](PROTOCOL.md)

## Results

Mean ± sample SD across seed means. Accuracy AUC is the trapezoidal integral of held-out accuracy over the five budgets divided by 20,000 updates. Cross-entropy is in nats per example.

| Start | Accuracy AUC | Starting accuracy | Final accuracy | Accuracy gain | Starting cross-entropy | Final cross-entropy |
|---|---:|---:|---:|---:|---:|---:|
| BP history | 79.61 ± 1.30% | 10.33 ± 1.28% | 88.86 ± 0.54% | +78.53 ± 1.01 pp | 4.152 ± 0.304 | 0.360 ± 0.017 |
| CBP history | 87.16 ± 0.29% | 10.09 ± 1.80% | 93.12 ± 0.06% | +83.03 ± 1.75 pp | 3.861 ± 0.300 | 0.216 ± 0.003 |
| Fresh | 86.74 ± 0.30% | 9.28 ± 0.50% | 93.04 ± 0.54% | +83.76 ± 0.46 pp | 2.350 ± 0.008 | 0.227 ± 0.017 |

| Paired contrast | Seed 1 AUC difference | Seed 2 AUC difference | Seed 3 AUC difference | Mean ± sample SD |
|---|---:|---:|---:|---:|
| CBP history − BP history | +8.17 pp | +8.21 pp | +6.27 pp | **+7.55 ± 1.11 pp** |

The difference emerged during learning. Mean CBP-history accuracy started **0.24 points below** BP history, reached **75.50% versus 55.79%** after 1,000 updates, and finished **4.26 ± 0.52 points ahead**. Final cross-entropy was lower for CBP history. The fresh comparison puts the gap in context. BP history averaged **7.13 ± 1.06 points less AUC** than Fresh, while CBP history averaged **0.42 ± 0.07 points more**. Their final accuracy differed by **0.08 ± 0.50 points** for CBP history minus Fresh. [Learning curve values](results/tables/learning_curve.csv) · [Seed summaries](results/tables/by_seed.csv) · [Paired probe contrasts](results/tables/paired_by_probe.csv) · [Across-seed estimates](results/tables/across_seeds.csv)

The pattern supports the hypothesis that CBP left starting weights that adapted better under common SGD, even after renewal stopped. The small comparison with Fresh shows how closely CBP history approached the fresh reference on these tasks. It leaves equivalence unresolved. The independent sample is **three training histories per method**. The nine probe tasks are repeated measurements nested within those histories. Conclusions apply to these permutations, this optimizer, and the 20,000-update budget. The probe leaves old-task retention, longer-horizon renewal effects, and the role of individual model components unresolved.

## Checks and measured runtime

- All six historical checkpoints and their associated evidence matched the recorded hashes and the final 9-million-update state. All **36** verified source artifacts and MNIST cache files still matched after the run.
- Fresh starts matched repeated constructions from the same seed, factory, source digest, and software versions. The original runs have no archived step-zero checkpoint for a direct byte comparison. Every branch's loaded start hash matched its intended state. Independent models and fresh optimizers were checked before the run, and immutable starting-state hashes were verified after each branch.
- All nine probe maps were distinct from one another and from all 450 historical maps. The manifest records map and sample-order hashes. All three conditions shared the verified order for their probe. The official train and test files matched the cached archive contents, with zero byte-identical images across the splits.
- Focused checks passed for an ordinary SGD update, branch isolation, and agreement between batched and direct evaluation on synthetic data. The completed run produced **27 branches, 540,000 SGD updates, 135 held-out metric records, and 1.35 million test-example evaluations**. The generated figures and tables matched a second build byte for byte.

The guarded run took **232.98 seconds** wall time, including **222.03 seconds** of online updates and **3.61 seconds** in held-out evaluation. The measured training rate was **2,432 updates/s** with one PyTorch CPU thread on logical CPU 4. The CPU package reached **82°C** and had a **69°C** median. The guard observed **116** in-window HWiNFO samples, with zero thermal-throttling flags or sustained-temperature warnings. The worker exited normally and released its temporary wake request. The Balanced power plan was preserved.

## Reproduce the extension

Follow the [reproduction guide](../../repro/README.md) to prepare the tested software, obtain MNIST, and train all six BP and CBP runs. The [original study protocol](PROTOCOL.md) documents the scientific design and the archival checks used for the reported experiment. The submission workflow reads and checks ordinary run outputs from fresh training.

```powershell
.\.venv\Scripts\python.exe -B extensions/checkpoint_adaptation/run_probe.py --runs runs/retrained --check-only
.\.venv\Scripts\python.exe -B extensions/checkpoint_adaptation/run_probe.py --runs runs/retrained --output runs/retrained/checkpoint-adaptation
$env:MPLCONFIGDIR = Join-Path $PWD 'tmp/results-analysis/mpl-cache'
.\tmp\results-analysis\.venv\Scripts\python.exe -B extensions/checkpoint_adaptation/analyze.py --run runs/retrained/checkpoint-adaptation --output tmp/p13-fresh-plots/extension
```

The first command checks the six starting checkpoints and probe inputs without running the adaptation study. The analyzer reads the new branch and evaluation logs and writes derived figures and tables to a fresh directory.

Codex assisted with the probe runner, artifact verification, analysis, and report drafting. The probe reuses the project's existing BP update and leaves the BP and CBP implementations unchanged. [Project AI Use Declaration](../../docs/index.html#references-ai-use)
