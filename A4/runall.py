"""Run the modular IFC analysis and write only per-function JSON results."""

import argparse
from pathlib import Path

from analyse_model.src.main import analyse_model
from format_results.src.main import format_results
from settings import MODEL_PATH
from function_outputs import collect_results, write_function_results


def main():
    parser = argparse.ArgumentParser(description="Run your analysis on a local IFC.")
    parser.add_argument(
        "model", nargs="?", type=Path,
        help="IFC path (defaults to MODEL_PATH in settings.py)",
    )
    parser.add_argument(
        "--results-dir",
        type=Path,
        help="Optional output root; writes <root>/<function>/results/run-<timestamp>-<id>/result.json",
    )
    args = parser.parse_args()
    if args.model is None:
        if not MODEL_PATH.strip():
            parser.error("Set MODEL_PATH in settings.py or pass an IFC path.")
        args.model = Path(MODEL_PATH)
        if not args.model.is_absolute():
            args.model = Path(__file__).resolve().parent / args.model
    if not args.model.is_file():
        parser.error(f"IFC file not found: {args.model}")

    import ifcopenshell

    model = ifcopenshell.open(str(args.model))
    run_analyses(model, args.results_dir)


def run_analyses(model, results_dir=None):
    result = collect_results(analyse_model, model, formatter=format_results)
    function_root = (Path(__file__).resolve().parent
                     if results_dir is None else Path(results_dir))
    write_function_results(result, function_root)


if __name__ == "__main__":
    main()
