"""Roast courier: carry the single-line roast from repo root to the judge box."""

import json
import os
import pathlib
from typing import NamedTuple


class Plan(NamedTuple):
    src_name: str
    dst_name: str
    span: tuple


PLAN = Plan("entry.txt", "entry.txt", (1, 200))  # judge reads nothing longer


def run(plan: Plan) -> dict:
    base = pathlib.Path(__file__).resolve().parent
    roast = (base / plan.src_name).read_text(encoding="utf-8").strip()
    low, high = plan.span
    good = low <= len(roast) <= high and roast != ""
    if good:
        target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        target.mkdir(parents=True, exist_ok=True)
        (target / plan.dst_name).write_text(roast, encoding="utf-8")
    return {"good": good, "len": len(roast)}


print(json.dumps(run(PLAN)))
