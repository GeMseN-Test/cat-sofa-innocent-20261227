#!/usr/bin/env python3
"""The Cat Who Definitely Didn't Touch the Sofa.

Gambar finalnya sudah disetujui JURAGAN: kucing hitam bermuka polos
duduk di samping sofa mustard yang sobek tiga, dan satu benang kuning
dari sobekan itu masih nyangkut di kaki depannya. Bukti dan muka tidak
bersalahnya bertabrakan dalam satu detik pandang.

Program ini hanya mengantar gambar tersebut ke folder output grader,
byte demi byte, persis seperti preview yang di-Gas. Tidak ada gambar
ulang, tidak ada kompresi, tidak ada perubahan isi apa pun.
"""

import os
import shutil
from pathlib import Path

# Batas gate bounty: satu gambar utuh, maksimal 1 MiB.
MAX_BYTES = 1024 * 1024


def deliver() -> Path:
    """Salin entry.jpg di samping file ini ke output sebagai entry.png."""
    here = Path(__file__).resolve().parent
    source = here / "entry.jpg"

    size = source.stat().st_size
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"entry.jpg {size} byte, di luar batas gate 1 MiB")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    # Mode diatur hanya pada file salinannya supaya grader bisa membacanya.
    # Folder output milik grader tidak pernah di-chmod atau dihapus.
    destination.chmod(0o644)
    return destination


def main() -> int:
    deliver()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
