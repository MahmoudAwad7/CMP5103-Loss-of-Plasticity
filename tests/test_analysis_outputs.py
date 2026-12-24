from pathlib import Path
import runpy

import pytest


PROJECT = Path(__file__).resolve().parents[1]
SCRIPTS = ("results/plot_results.py", "extensions/checkpoint_adaptation/analyze.py")


@pytest.mark.parametrize("script", SCRIPTS)
def test_analysis_rejects_output_in_raw_tree(script, tmp_path):
    checked_output = runpy.run_path(str(PROJECT / script))["checked_output"]
    raw = tmp_path / "raw"
    raw.mkdir()
    receipt = raw / "summary.json"
    receipt.write_text("original receipt", encoding="utf-8")

    for path in (raw, raw / "derived"):
        with pytest.raises((ValueError, RuntimeError), match="outside"):
            checked_output(raw, path)

    assert receipt.read_text(encoding="utf-8") == "original receipt"
    assert not (raw / "derived").exists()


@pytest.mark.parametrize("script", SCRIPTS)
def test_analysis_rejects_existing_exports(script, tmp_path):
    checked_output = runpy.run_path(str(PROJECT / script))["checked_output"]
    raw = tmp_path / "raw"
    output = tmp_path / "exports"
    assert checked_output(raw, output) == output.resolve()

    (output / "tables").mkdir(parents=True)
    with pytest.raises((ValueError, RuntimeError), match="fresh analysis output"):
        checked_output(raw, output)


def test_probe_rejects_existing_summary_in_separate_directory(tmp_path):
    checked_output = runpy.run_path(str(PROJECT / SCRIPTS[1]))["checked_output"]
    output = tmp_path / "archive"
    output.mkdir()
    receipt = output / "summary.json"
    receipt.write_text("other receipt", encoding="utf-8")

    with pytest.raises(ValueError, match="summary.json"):
        checked_output(tmp_path / "run", output)
    assert receipt.read_text(encoding="utf-8") == "other receipt"
