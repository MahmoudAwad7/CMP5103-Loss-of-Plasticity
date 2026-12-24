# CMP5103 — Loss of Plasticity in Deep Continual Learning

This project reproduces the BP–CBP accuracy-over-tasks comparison in the left panel of Extended Data Figure 4a at reduced scale. It uses three paired seeds, 150 tasks per run, 60,000 examples per task, and a three-hidden-layer ReLU MLP of width 100. The six main trajectories and the common-SGD checkpoint adaptation extension are complete. [Dohare et al. (2024)](https://doi.org/10.1038/s41586-024-07711-7)

[Project Website — Full Academic Report](https://mahmoudawad7.github.io/CMP5103-Loss-of-Plasticity/)

- [Academic project report source](docs/index.html)
- [Main results and comparison with the paper](results/README.md)
- [Checkpoint adaptation extension](extensions/checkpoint_adaptation/README.md)
- [Reproduction instructions](repro/README.md)
- [Implementation decisions and paper provenance](docs/index.html#implementation)
- [References and AI Use](docs/index.html#references-ai-use)

## Layout

| Path | Purpose |
|---|---|
| `docs/` | Complete academic report, ten displayed SVGs, and eight methodology figure generators |
| `src/p13/` | Primary scientific code: paired data, MLP, BP and CBP updates, training loop, and checkpoints |
| `configs/` | Optional CPU smoke configuration for a short checkpoint walkthrough |
| `repro/configs/` | Six pinned study configurations with separate output paths |
| `results/`, `extensions/checkpoint_adaptation/` | Analysis, figures, tables, and the frozen extension protocol |
| `tests/` | Focused checks for data, scoring, renewal, checkpointing, and analysis-output safety |

## Preview the report locally

From the repository root, serve the report with Python and open [the local preview](http://127.0.0.1:8765/). The preview uses MathJax over the internet to render equations.

```powershell
py -3.12 -m http.server 8765 --bind 127.0.0.1 --directory docs
```

## Environment and quick checks

The scientific runs used Windows, Python **3.12.10**, PyTorch **2.9.1+cpu**, torchvision **0.24.1+cpu**, NumPy **2.5.4**, and one PyTorch CPU thread per worker. Use the CPU lock to match the tested environment. Analysis also works from the separate plotting environment described in the reproduction guide.

Run these commands from the project root in PowerShell. The `py -3.12` launcher can select any installed 3.12 patch release. Check that the virtual environment reports `Python 3.12.10` before installing dependencies. Skip setup if the matching `.venv` already exists.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe --version
.\.venv\Scripts\python.exe -m pip install -r requirements-cpu.lock.txt
.\.venv\Scripts\python.exe -m pip install --no-build-isolation --no-deps -e .
.\.venv\Scripts\python.exe -m pytest -q
```

The tests use small fixtures. For an optional CPU checkpoint walkthrough, choose a fresh output directory. `--max-steps` counts additional updates, including after resume.

```powershell
.\.venv\Scripts\python.exe -m p13.train --config configs/smoke_bp.json --max-steps 23 --output-dir runs/example-bp
.\.venv\Scripts\python.exe -m p13.train --resume runs/example-bp/checkpoint.pt --max-steps 100
```

## Scientific method and evidence

Both methods make one prediction before each SGD update. The paired runs share the model initialization, task-specific pixel permutations, and example order. The stream generates these deterministically from separate seed roles, and every task uses one randomized pass through the MNIST training split.

CBP updates an exponential moving average of activation magnitude times the sum of outgoing weight magnitudes. It uses the prediction activation and the post-SGD outgoing weights. A unit becomes eligible after its age exceeds 100, and accumulated credit strictly above one permits one renewal in that layer. The selected unit receives new Kaiming-uniform incoming weights. Its bias, utility, age, and outgoing weights reset to zero. Zeroing takes precedence for edges shared by adjacent renewed units. The study uses learning rate 0.003, decay 0.99, and replacement rate 10⁻⁶. The released author configuration uses `adaptable_contribution`. The historical utility variant for the published curve remains uncertain. [Implementation details and source links](docs/index.html#implementation)

A run writes `run.json`, `metrics.jsonl`, `checkpoint.pt`, and `summary.json`. Checkpoints hold the stream cursor, model and optimizer, method and global RNG, CBP utility/age/credit, counters, and committed metrics. Resume reconstructs the log from the last committed checkpoint and checks the saved configuration, dataset fingerprint, and software versions. Keep the implementation unchanged between invocations.

## Rebuild figures or retrain

The [academic report](docs/index.html), published tables, and figures are included as completed-study outputs. To repeat the study, use official MNIST and the six pinned configurations in `repro/configs/`. The extension reads the resulting checkpoints directly. The plotting scripts regenerate figures and tables from the new logs in fresh output directories.

See the [reproduction guide](repro/README.md) for the complete workflow and [commands for all ten figures](repro/README.md#regenerate-website-figures). The original main study took about 4 h 54 min across three paired CPU sessions, with 8 h 37 min summed across workers. Serial runs take longer.
