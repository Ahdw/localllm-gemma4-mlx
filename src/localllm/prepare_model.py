from __future__ import annotations

import argparse
import shutil
from pathlib import Path

from .mlx_patch import ensure_mlx_gemma4_patch


DEFAULT_TARGET = Path.home() / "dev" / "models" / "gemma4"
REQUIRED_FILES = ("config.json", "model.safetensors", "tokenizer.json")


def copy_model(source: Path, target: Path) -> None:
    if not source.exists():
        raise FileNotFoundError(f"Source model directory not found: {source}")

    if source.resolve() == target.resolve():
        return

    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(source, target)


def validate_model(target: Path) -> None:
    missing = [name for name in REQUIRED_FILES if not (target / name).exists()]
    if missing:
        missing_str = ", ".join(missing)
        raise FileNotFoundError(f"Missing required files in {target}: {missing_str}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--target", default=str(DEFAULT_TARGET))
    parser.add_argument(
        "--source-dir",
        default=None,
        help="Optional local model directory to copy into the target path.",
    )
    args = parser.parse_args()

    ensure_mlx_gemma4_patch()

    target = Path(args.target).expanduser().resolve()
    target.parent.mkdir(parents=True, exist_ok=True)

    if args.source_dir is not None:
        source = Path(args.source_dir).expanduser().resolve()
        copy_model(source, target)

    validate_model(target)
    print(str(target))


if __name__ == "__main__":
    main()
