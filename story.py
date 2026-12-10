#!/usr/bin/env python3
"""ARCHon AI Story Kit: plan a story before you spend time or money making it.

  python story.py new     "My Story"              make a folder with every worksheet
  python story.py status  "My Story"              what is done, what is next
  python story.py done    "My Story" <stage>      mark a worksheet as finished
  python story.py approve "My Story" --words "Yes, start."   YOUR own words, never the AI's

From your own voice or render script:  from story import require; require("My Story")
It stops the script until every stage is done and you have approved.
No dependencies. Python 3.9+. MIT, (c) 2026 ARCHon.
"""
import argparse, datetime, hashlib, json, os, shutil, sys
from pathlib import Path

STAGES = [
    ("idea", "01-idea.md", "Three ideas written, one picked by you"),
    ("originality", "02-originality.md", "No existing story is the same"),
    ("brief", "03-brief.md", "Seven-line brief, frozen"),
    ("script", "04-script.md", "Full script in simple words"),
    ("rules", "05-rules.md", "How the magic, machine or world works"),
    ("map", "06-map.md", "Every place mapped, one map image each"),
    ("cast", "07-cast.md", "One model sheet per character"),
    ("props", "08-props.md", "One sheet per important item or effect"),
    ("ledger", "09-ledger.md", "Who is where, every scene"),
    ("style", "10-style.md", "Art style locked"),
    ("review", "11-plot-hole-review.md", "Plot holes hunted and fixed"),
]
HERE = Path(__file__).resolve().parent
NAMES = [s[0] for s in STAGES]
FILES = {s[0]: s[1] for s in STAGES}

def _hash(p): return hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
def _gate(d): return Path(d) / "gate.json"

def load(d):
    if not _gate(d).exists():
        sys.exit(f'No story in "{d}". Make one first: python story.py new "{d}"')
    return json.loads(_gate(d).read_text(encoding="utf-8"))

def _words(p): return "".join(p.read_text(encoding="utf-8-sig", errors="replace").split())

def save(d, g):
    tmp = _gate(d).with_suffix(".tmp")          # write first, then swap, so a crash can't lose your progress
    tmp.write_text(json.dumps(g, indent=2, ensure_ascii=False), encoding="utf-8")
    os.replace(tmp, _gate(d))
def today(): return datetime.date.today().isoformat()

def new(d):
    d = Path(d)
    if d.exists() and any(d.iterdir()): sys.exit(f'"{d}" already exists and is not empty. Nothing was changed.')
    d.mkdir(parents=True, exist_ok=True)
    for t in sorted((HERE / "templates").glob("*.md")): shutil.copy(t, d / t.name)
    save(d, {"stages": {}, "approved": None})
    print(f'Made "{d}". Start with {d / "01-idea.md"}')

def state(d, g, k):
    """done, changed (edited after it was marked) or todo"""
    h, p = g["stages"].get(k), Path(d) / FILES[k]
    if not h: return "todo"
    return "done" if p.exists() and _hash(p) == h["hash"] else "changed"

def missing(d):
    g = load(d)
    out = [k for k in NAMES if state(d, g, k) != "done"]
    a = g.get("approved")
    if not a or a["hashes"] != {k: g["stages"].get(k, {}).get("hash") for k in NAMES}: out.append("approve")
    return out

def status(d):
    g, mark = load(d), {"done": "[x]", "todo": "[ ]", "changed": "[!]"}
    for k, f, text in STAGES:
        s = state(d, g, k)
        print(f"{mark[s]} {k:<12} {text}" + ("  (edited after it was marked: check it, then mark it again)" if s == "changed" else ""))
    m = missing(d)
    print(f'{"[ ]" if "approve" in m else "[x]"} {"approve":<12} You said yes, in your own words')
    print("\nREADY. You can make the voice, pictures and animation." if not m else f"\nNOT READY. Next: {m[0]}")
    return 0 if not m else 2

def done(d, k):
    g, p = load(d), Path(d) / FILES[k]
    if not p.exists(): sys.exit(f"{p} is missing.")
    t = HERE / "templates" / FILES[k]
    if _words(p) in ("", _words(t) if t.exists() else ""): sys.exit(f"{p} is still the blank worksheet. Fill it in first.")
    g["stages"][k] = {"date": today(), "hash": _hash(p)}
    save(d, g); print(f"Done: {k}")

def approve(d, words):
    g = load(d)
    todo = [k for k in NAMES if state(d, g, k) != "done"]
    if todo: sys.exit("Not ready to approve. Still open: " + ", ".join(todo))
    if not words.strip(): sys.exit("Approval needs your own words.")
    g["approved"] = {"date": today(), "words": words, "hashes": {k: g["stages"][k]["hash"] for k in NAMES}}
    save(d, g); print("Approved.")

def require(d):
    """Looks next to story.py, so it works no matter where your script was started from."""
    d = HERE / d
    m = missing(d)
    if m: sys.exit(f'STOP: "{d}" is not ready. Still open: {", ".join(m)}')

def main(argv=None):
    p = argparse.ArgumentParser(description="Plan an AI story before making it.")
    s = p.add_subparsers(dest="cmd", required=True)
    for n in ("new", "status", "done", "approve"):
        q = s.add_parser(n); q.add_argument("story")
        if n == "done": q.add_argument("stage", choices=NAMES)
        if n == "approve": q.add_argument("--words", required=True)
    a = p.parse_args(argv)
    if a.cmd == "new": new(a.story)
    elif a.cmd == "status": return status(a.story)
    elif a.cmd == "done": done(a.story, a.stage)
    else: approve(a.story, a.words)
    return 0

if __name__ == "__main__": sys.exit(main())
