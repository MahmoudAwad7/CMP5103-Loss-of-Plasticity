# Reproduce the study

The [academic report](../docs/index.html) and its tables and figures document the completed experiments. The steps below run a fresh study and write new outputs. To preview the report, follow the [root README](../README.md#preview-the-report-locally).

## Setup

Use the tested 64-bit Windows environment with Python 3.12.10, PyTorch 2.9.1+cpu, and torchvision 0.24.1+cpu. Follow the [CPU environment setup](../README.md#environment-and-quick-checks). Run these commands in PowerShell from the repository root. Acquire official MNIST for training, extension evaluation, and Figure 2.

```powershell
$train = '.\.venv\Scripts\python.exe'
& $train -B -c "from torchvision.datasets import MNIST; MNIST('data', train=True, download=True); MNIST('data', train=False, download=True)"
```

## Retrain separately

Start with a fresh `runs/retrained/` directory tree. The six configurations use the published study's scaled settings. Each run writes its configuration, online metric records, summary, and checkpoint. The analyzer and extension check those outputs directly.

```powershell
foreach ($config in (Get-ChildItem repro/configs -File -Filter 'seed*.json' | Sort-Object Name)) {
    & $train -B -m p13.train --config $config.FullName --run-to-completion
    if ($LASTEXITCODE -ne 0) { throw "Training failed for $($config.Name)." }
}
```

If a run is interrupted, resume that run from its own checkpoint. For example:

```powershell
& $train -B -m p13.train --resume runs/retrained/scientific-seed1-20261124/bp/train/checkpoint.pt --run-to-completion
```

The original main runs took 4 h 54 min across three paired CPU sessions. Worker times summed to 8 h 37 min. The extension took 3 min 53 s. Runtime depends on hardware and execution strategy.

## Run the extension

After all six runs finish, run the 27 adaptation branches from their task-150 checkpoints. Use a fresh output directory.

```powershell
& $train -B extensions/checkpoint_adaptation/run_probe.py --runs runs/retrained --output runs/retrained/checkpoint-adaptation
```

For an input check without running the adaptation study, replace `--output runs/retrained/checkpoint-adaptation` with `--check-only`.

## Regenerate website figures

Use the separate, pinned plotting environment. The analysis scripts read the completed run logs and write figures and tables to fresh destinations. These produce the equivalents of Figures 9 and 10 for the new runs. The existing figures and tables stay in place.

```powershell
& $train -m venv tmp/results-analysis/.venv
$plot = '.\tmp\results-analysis\.venv\Scripts\python.exe'
& $plot -m pip install -r results/requirements.txt
$env:MPLCONFIGDIR = Join-Path $PWD 'tmp/results-analysis/mpl-cache'
& $plot -B results/plot_results.py --runs runs/retrained --output tmp/p13-fresh-plots/main
& $plot -B extensions/checkpoint_adaptation/analyze.py --run runs/retrained/checkpoint-adaptation --output tmp/p13-fresh-plots/extension
```

The methodology generators require no training. Figures 1 and 3 through 8 use the standard library. Figure 2 uses NumPy and Pillow from the plotting environment and the extracted MNIST files from Setup.

```powershell
$method = 'tmp/p13-fresh-plots/method'
New-Item -ItemType Directory -Path $method -ErrorAction Stop | Out-Null
& $plot -B docs/figures/make_figure_01_loss_of_plasticity.py --output "$method/loss_of_plasticity.svg"
& $plot -B docs/figures/make_figure_02_permuted_mnist.py --mnist-raw data/MNIST/raw --output "$method/figure_02_permuted_mnist.svg"
foreach ($script in (Get-ChildItem docs/figures -File -Filter 'make_figure_*.py' | Where-Object Name -Match '^make_figure_0[3-8]_')) {
    $svg = $script.BaseName -replace '^make_', ''
    & $plot -B $script.FullName --output "$method/$svg.svg"
}
```

Use new analysis output paths on repeat runs. The original run records, checkpoints, and archival verification tools are retained separately from this submission.
