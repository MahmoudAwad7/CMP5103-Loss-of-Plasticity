# Loss of Plasticity in Online Permuted MNIST

Across all three paired seeds, continual backpropagation (CBP) preserved online accuracy better than ordinary backpropagation (BP). Both methods started near 92.8%. Over the final 10 tasks, CBP led by **4.98 ± 0.33 percentage points** (paired mean ± sample standard deviation).

![Mean pre-update online accuracy across 150 Permuted MNIST tasks. BP declines from roughly 93% to 87%. CBP stays near 92%. Bands show one sample standard deviation around each method mean across three paired seeds.](figures/accuracy_across_seeds.png)

**Figure 1.** Each point is the mean accuracy across three seeds at one task. Shading shows ±1 sample standard deviation. Task traces are unsmoothed. [Vector figure](figures/accuracy_across_seeds.svg)

**Individual trajectories.** The three figures share the same axis limits. [Seed 1](figures/accuracy_seed_1.png) · [Seed 2](figures/accuracy_seed_2.png) · [Seed 3](figures/accuracy_seed_3.png)

## Experimental setup

Both methods trained a three-hidden-layer ReLU MLP with 100 units per layer for 150 tasks. Each task applies a single pixel permutation to the 60,000 MNIST training images and presents them once in randomized order. Both methods use online SGD with a learning rate of 0.003 and one update per example. Within each seed, the pair shares the initial weights, task permutations, and sample order. CBP uses contribution utility, exponential decay 0.99, maturity threshold 100, and replacement rate 10⁻⁶. [Implementation and provenance](../docs/index.html#implementation)

For each example, we record its classification before the update. Task accuracy is the fraction correct over that task’s 60,000 examples. This score reflects how well a model adapts during the current task. The experiment contains no held-out test evaluation or previous-task retention test. The three paired seeds are the units for descriptive variability.

## Results

| Metric | BP mean ± SD | CBP mean ± SD | Paired CBP − BP mean ± SD |
|---|---:|---:|---:|
| Tasks 1–10 | 92.77 ± 0.07% | 92.82 ± 0.06% | +0.05 ± 0.02 pp |
| Tasks 141–150 | 87.38 ± 0.34% | 92.36 ± 0.07% | +4.98 ± 0.33 pp |
| All 150 tasks | 89.35 ± 0.05% | 92.40 ± 0.02% | +3.05 ± 0.04 pp |
| Last 10 minus first 10 | −5.39 ± 0.37 pp | −0.46 ± 0.13 pp | +4.93 ± 0.35 pp |

For each statistic, we first summarize a trajectory within a seed. The paired advantage is calculated by subtracting BP from CBP within each seed before calculating the mean and sample SD. The last row gives signed change, so a positive paired contrast means CBP lost fewer percentage points.

| Seed | BP change, last 10 minus first 10 | CBP change, last 10 minus first 10 | CBP advantage, last 10 | CBP advantage, all tasks |
|---|---:|---:|---:|---:|
| 1 | −5.78 pp | −0.45 pp | +5.37 pp | +3.05 pp |
| 2 | −5.35 pp | −0.60 pp | +4.81 pp | +3.09 pp |
| 3 | −5.04 pp | −0.34 pp | +4.77 pp | +3.01 pp |

BP declined by 5.04–5.78 points across the three seeds. CBP had a smaller decline in every pair. Three seeds characterize the observed spread in this experiment. They leave the population effect and its uncertainty imprecisely determined.

## Comparison with Dohare et al.

Extended Data Figure 4a (left) in *Loss of plasticity in deep continual learning* shows declining BP accuracy and relatively stable CBP accuracy, with CBP achieving the highest online accuracy of the seven methods shown. Our two-method comparison agrees qualitatively with the BP–CBP pattern over the shorter, narrower experiment. [Dohare et al. (2024), Extended Data Figure 4a and Methods](https://www.nature.com/articles/s41586-024-07711-7.pdf)

| Design choice | Published Extended Data Fig. 4a (left) | This scaled reproduction |
|---|---:|---:|
| Hidden ReLU layers × width | 3 × 2,000 | 3 × 100 |
| Tasks × examples per task | 800 × 60,000 | 150 × 60,000 |
| Online updates per run | 48 million | 9 million |
| Examples per update | 1 | 1 |
| SGD learning rate for BP and CBP | 0.003 | 0.003 |
| Methods shown | 7 | BP and CBP |
| Repetitions | 30 independent runs | 3 paired seeds |
| Shaded bands | ±1 standard error | ±1 sample standard deviation |

The paper’s separate width sweep includes a width-100, 150-task BP experiment in Extended Data Figure 3b. Our figure is a scaled reproduction of the BP–CBP comparison. A difference in absolute accuracy or decline can reflect model width, task horizon, random streams, or implementation choices. This study measures online accuracy through task 150. Evidence about longer horizons, comparisons to the other five methods, and the paper’s representation diagnostics remains outside its scope. [Published Methods and Extended Data Figures 3 and 4](https://www.nature.com/articles/s41586-024-07711-7.pdf)

Our CBP uses the absolute activation times the sum of absolute outgoing weights, with an uncorrected exponential moving average. This follows the paper’s prose definition of unit utility as the sum of outgoing connection contributions. The authors’ released Permuted MNIST configuration selects `adaptable_contribution`, and the exact utility path used to produce the historical curve remains unverified. This difference limits numerical comparisons to the published curves. [Contribution utility and Equation 1](https://www.nature.com/articles/s41586-024-07711-7.pdf) · [Authors’ released configuration](https://github.com/shibhansh/loss-of-plasticity/blob/a6b79580d85f3025bdb601566d3627c5f489f13b/lop/permuted_mnist/cfg/cbp.json) · [Project implementation details](../docs/index.html#implementation)

## Reproduce the figures and tables

Follow the [reproduction guide](../repro/README.md#retrain-separately) to run the six pinned experiments and [set up the plotting environment](../repro/README.md#regenerate-website-figures).

```powershell
$env:MPLCONFIGDIR = Join-Path $PWD 'tmp/results-analysis/mpl-cache'
.\tmp\results-analysis\.venv\Scripts\python.exe -B results/plot_results.py --runs runs/retrained --output tmp/p13-fresh-plots/main
```

The script reads the standard run metadata, summaries, and metric logs. It reconciles 900 task totals with 54,000 metric-window records before calculating means, deviations, and paired contrasts. Write the new analysis to a fresh destination.

- [Analysis and plotting script](plot_results.py)
- [Task accuracy for every seed, means, and sample SDs](tables/accuracy_by_task.csv)
- [Per-seed summary](tables/summary_by_seed.csv)
- [Three-seed summary and paired contrasts](tables/summary_across_seeds.csv)

Codex assisted with the artifact verification, plots, and draft analysis. [Project AI Use Declaration](../docs/index.html#references-ai-use)
