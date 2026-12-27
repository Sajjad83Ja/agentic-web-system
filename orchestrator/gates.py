#!/usr/bin/env python3
"""Gate packets + human approval recording. Agents prepare packets; only a
human approves (approve requires --human flag typed by the human/orchestrator
after the human said so in chat). Stdlib only.
Usage:
  gates.py packet <G1..G6> <spec-dir>     -> writes specs/NNN/gates/Gx-packet.md from template
  gates.py approve <Gx> --human <name>    -> record approval in state + dashboard
  gates.py reject <Gx> --human <name> [changes]
  gates.py check <Gx>                     -> exit 0 if approved else 1 (CI gate check)
"""
import json, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; STATE=ROOT/"orchestrator/state.json"
NAMES={"G1":"Requirements approved","G2":"Design approved (UX+architecture)","G3":"Plan approved",
"G4":"Feature accepted","G5":"Security signed off","G6":"Release approved"}
def load(): return json.loads(STATE.read_text(encoding="utf-8"))
def save(s): STATE.write_text(json.dumps(s,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
def main(argv):
    if not argv: print(__doc__); return 1
    cmd=argv[0]
    if cmd=="packet":
        g,spec=argv[1],Path(argv[2]); d=spec/"gates"; d.mkdir(parents=True,exist_ok=True)
        tpl=(ROOT/"templates/gate-packet.md").read_text(encoding="utf-8")
        out=d/f"{g}-packet.md"
        out.write_text(tpl.replace("G<N> <name>",f"{g} {NAMES[g]}"),encoding="utf-8")
        print(out); return 0
    if cmd in ("approve","reject"):
        g=argv[1]
        if "--human" not in argv: print("REFUSED: gate decisions are human-only; pass --human <name> after the human decided."); return 1
        name=argv[argv.index("--human")+1]; s=load()
        s["gates"][g].update(status="approved" if cmd=="approve" else "changes_requested",approver=name,
                             updated=datetime.now(timezone.utc).isoformat(timespec="seconds"))
        save(s); sys.path.insert(0,str(ROOT/"orchestrator")); import progress; progress.render(s)
        print(f"{g} {s['gates'][g]['status']} by {name}"); return 0
    if cmd=="check":
        st=load()["gates"][argv[1]]["status"]; print(f"{argv[1]}: {st}"); return 0 if st=="approved" else 1
    print(__doc__); return 1
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
