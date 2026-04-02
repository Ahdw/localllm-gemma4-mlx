from __future__ import annotations

from pathlib import Path


def ensure_mlx_gemma4_patch() -> Path:
    import mlx_lm.models

    target = Path(mlx_lm.models.__file__).resolve().parent / "gemma4.py"
    source = Path(__file__).resolve().with_name("vendor_mlx_gemma4.py")
    source_text = source.read_text()

    if target.exists() and target.read_text() == source_text:
        return target

    target.write_text(source_text)
    return target
