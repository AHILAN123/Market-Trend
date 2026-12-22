#!/usr/bin/env python3
"""Make a copy of dataset_release/ that is ready for Hugging Face. Nothing is uploaded: see RELEASING.md.

    python scripts/huggingface_folder.py someone/market-trend-india      # writes dist/huggingface/

Hugging Face reads its settings (licence, tags, one entry per table) from a block at the top of README.md. GitHub would
show that block as a long table above the text, so only this copy has it.
"""
from __future__ import annotations

import hashlib
import shutil
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis" / "python"))
from build_dataset_release import RELEASE, hub_settings  # noqa: E402

LOAD = """## How to load

With the `datasets` library, one table at a time:

```python
from datasets import load_dataset

obs = load_dataset("{hub_id}", "observations", split="train")
iit = load_dataset("{hub_id}", "iit_placements", split="train").to_pandas()
```

"""


def build(hub_id: str, out: Path) -> Path:
    if hub_id.count("/") != 1 or "<" in hub_id:
        raise SystemExit("give the dataset's name on Hugging Face, like someone/market-trend-india")
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(RELEASE, out)
    names = sorted((p.stem for p in out.glob("*.csv")), key=lambda n: (n != "observations", n))  # the first one is shown by default
    rows = sum(len(pd.read_csv(out / f"{n}.csv", usecols=["status"])) for n in names)
    card = (out / "README.md").read_text(encoding="utf-8")
    assert card.count("## How to load\n\n") == 1
    card = card.replace("## How to load\n\n", LOAD.replace("{hub_id}", hub_id))
    (out / "README.md").write_text(hub_settings(names, rows) + card, encoding="utf-8")
    files = sorted(p for p in out.iterdir() if p.name != "CHECKSUMS.sha256")
    (out / "CHECKSUMS.sha256").write_text(
        "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n" for p in files), encoding="utf-8")
    return out


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    print(f"ready: {build(sys.argv[1], ROOT / 'dist' / 'huggingface')}")
