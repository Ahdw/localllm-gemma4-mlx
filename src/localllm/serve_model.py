from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

from .mlx_patch import ensure_mlx_gemma4_patch


DEFAULT_MODEL = Path.home() / "dev" / "models" / "gemma4"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default=str(DEFAULT_MODEL))
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default="8080")
    args = parser.parse_args()

    ensure_mlx_gemma4_patch()

    model = Path(args.model).expanduser().resolve()
    if not model.exists():
        raise FileNotFoundError(f"Model directory not found: {model}")

    env = os.environ.copy()
    env["PYTHONUNBUFFERED"] = "1"
    launch_cwd = str(model.parent)
    cmd = [
        sys.executable,
        "-m",
        "mlx_lm.server",
        "--model",
        model.name,
        "--host",
        args.host,
        "--port",
        args.port,
    ]
    raise SystemExit(subprocess.call(cmd, env=env, cwd=launch_cwd))


if __name__ == "__main__":
    main()
