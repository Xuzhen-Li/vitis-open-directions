#!/usr/bin/env python3
"""Evaluate the gates in gates.yaml against a flat JSON metrics file.

Exit codes: 0 pass, 1 stop, 2 invalid input or unlocked gates.
Only the Python standard library is used.
"""
import argparse
import hashlib
import json
import operator
import re
import sys
from pathlib import Path

OPS = {">=": operator.ge, "<=": operator.le, "==": operator.eq}


def parse_gates(text):
    lock = re.search(r'^lock_status:\s*"?(\w+)"?\s*$', text, re.M)
    gates, cur, inside = [], None, False
    for line in text.splitlines():
        if line.startswith("gates:"):
            inside = True
            continue
        if inside and line and not line.startswith(" "):
            break
        if not inside:
            continue
        m = re.match(r'^\s*(- )?(\w+):\s*(.+?)\s*$', line)
        if not m:
            continue
        if m.group(1):
            cur = {}
            gates.append(cur)
        cur[m.group(2)] = m.group(3).strip('"')
    return (lock.group(1) if lock else None), gates


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gates", required=True)
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    raw = Path(a.gates).read_bytes()
    lock, gates = parse_gates(raw.decode("utf-8"))
    if lock != "locked" or not gates:
        print("gates.yaml is not locked or has no gates", file=sys.stderr)
        return 2
    metrics = json.loads(Path(a.metrics).read_text())
    out = Path(a.out)
    failures = []
    for g in gates:
        op = OPS.get(g.get("operator"))
        if op is None:
            print(f"unknown operator in {g}", file=sys.stderr)
            return 2
        val = metrics.get(g["metric"])
        if not isinstance(val, (int, float)) or isinstance(val, bool) or val != val:
            failures.append(f"{g['id']}: metric {g['metric']} missing or not numeric -> STOP")
        elif not op(val, float(g["threshold"])):
            failures.append(f"{g['id']}: {g['metric']}={val}, required {g['operator']} {g['threshold']} -> {g['on_fail']}")
    if failures:
        with open(out / "STOP_TRIGGERED.md", "x") as fh:
            fh.write("# Stop triggered\n\n" + "\n".join("- " + f for f in failures) + "\n")
        print("\n".join(failures), file=sys.stderr)
        return 1
    token = {"gates_sha256": hashlib.sha256(raw).hexdigest(), "metrics": metrics}
    with open(out / "GATE_PASSED.json", "x") as fh:
        json.dump(token, fh, indent=2)
    return 0


if __name__ == "__main__":
    sys.exit(main())
