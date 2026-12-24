"""Explicitly bounded CLI. No command silently starts a full study."""

from __future__ import annotations

import argparse
from dataclasses import replace
import json

from .config import ExperimentConfig
from .runner import Experiment, load_data, resume_experiment


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--config")
    source.add_argument("--resume", help="local, trusted checkpoint.pt")
    limit = parser.add_mutually_exclusive_group(required=True)
    limit.add_argument("--max-steps", type=int, help="maximum ADDITIONAL online updates in this invocation")
    limit.add_argument("--inspect", action="store_true", help="print workload only; do not load data or run")
    limit.add_argument("--run-to-completion", action="store_true", help="explicit long-run opt-in; not used in infrastructure checks")
    parser.add_argument("--download", action="store_true", help="explicitly allow standard MNIST acquisition for a new run")
    parser.add_argument("--output-dir", help="new run only; existing directories are never overwritten")
    args = parser.parse_args()
    if args.max_steps is not None and args.max_steps <= 0:
        parser.error("max-steps must be positive")
    if args.resume:
        if args.inspect or args.download or args.output_dir:
            parser.error("resume accepts a run limit only; use the checkpoint's configuration and cached data")
        experiment = resume_experiment(args.resume)
    else:
        config = ExperimentConfig.read(args.config)
        if args.output_dir:
            config = replace(config, output_dir=args.output_dir)
        if args.inspect:
            workload = {
                "config": config.to_dict(),
                "updates_per_seed": config.total_updates,
                "three_seeds_two_methods_updates": config.total_updates * 6,
                "cbp_status": "available",
            }
            print(json.dumps(workload, indent=2))
            return
        data = load_data(config, download=args.download)
        experiment = Experiment(config, data, config.output_dir)
    if args.run_to_completion:
        steps = experiment.stream.total_steps
    else:
        steps = args.max_steps
    print(json.dumps(experiment.run(steps), indent=2))


if __name__ == "__main__":
    main()
