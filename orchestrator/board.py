#!/usr/bin/env python3
"""Task board parser/updater. Board = Markdown table in specs/NNN/tasks.md
Columns: | ID | Task | Owner | Group | Files | Depends | Risk | State |
States: todo in_progress in_review changes_requested merged blocked
Usage:
  board.py counts <tasks.md>          -> print counts, sync state.json + dashboard
  board.py move <tasks.md> <ID> <state>
  board.py ready <tasks.md>           -> todo tasks whose deps are merged (max 2 dispatch)
Stdlib only.
"""
import json, re, sys
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; STATE=ROOT/"orchestrator/state.json"
STATES=["todo","in_progress","in_review","changes_requested","merged","blocked"]
def parse(path):
    rows=[]
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"): continue
        cells=[c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells)>=8 and cells[0] not in ("ID","---") and not set(cells[0])<=set("-: "):
            rows.append(dict(id=cells[0],task=cells[1],owner=cells[2],group=cells[3],files=cells[4],depends=cells[5],risk=cells[6],state=cells[7]))
    return rows
def counts(rows):
    c=Counter(r["state"] for r in rows); return {s:c.get(s,0) for s in STATES}
def sync(rows):
    st=json.loads(STATE.read_text(encoding="utf-8")); st["task_counts"]=counts(rows)
    STATE.write_text(json.dumps(st,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    sys.path.insert(0,str(ROOT/"orchestrator")); import progress; progress.render(st)
def main(argv):
    if len(argv)<2: print(__doc__); return 1
    cmd,path=argv[0],argv[1]; rows=parse(path)
    if cmd=="counts": print(counts(rows)); sync(rows); return 0
    if cmd=="ready":
        merged={r["id"] for r in rows if r["state"]=="merged"}
        active=sum(1 for r in rows if r["state"]=="in_progress")
        ready=[r for r in rows if r["state"]=="todo" and all(d.strip() in merged or d.strip() in ("-","") for d in r["depends"].split(","))]
        print(f"active={active} (max 2); ready:")
        for r in ready: print(f"  {r['id']} [{r['group']}] {r['owner']}: {r['task']} files={r['files']}")
        return 0
    if cmd=="move":
        tid,state=argv[2],argv[3]
        if state not in STATES: print("invalid state"); return 1
        text=Path(path).read_text(encoding="utf-8"); out=[]; hit=False
        for line in text.splitlines():
            cells=[c.strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
            if len(cells)>=8 and cells[0]==tid:
                cells[7]=state; line="| "+" | ".join(cells)+" |"; hit=True
            out.append(line)
        if not hit: print(f"task {tid} not found"); return 1
        Path(path).write_text("\n".join(out)+"\n",encoding="utf-8"); sync(parse(path)); print(f"{tid} -> {state}"); return 0
    print(__doc__); return 1
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
