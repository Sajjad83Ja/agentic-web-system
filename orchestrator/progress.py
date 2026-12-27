#!/usr/bin/env python3
"""Progress tracker v3: 8 stages, gates G1-G6, offline dashboard.html (10s refresh).
Usage:
  progress.py status | render | preview
  progress.py update <stage> <percent> "<detail>" <todo|active|blocked|done> [agent]
  progress.py gate <G1..G6> <pending|approved|rejected|changes_requested> [approver]
  progress.py lane <express|standard|feature|critical>
  progress.py target "<repo>" "<path>" ; progress.py budget <used> <limit> [unit]
  progress.py project "<name>"
Stages: requirements ux architecture planning build verify release operate
"""
import copy, html, json, sys
from datetime import datetime, timezone
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent; STATE=ROOT/"orchestrator/state.json"; DASH=ROOT/"dashboard.html"
WEIGHTS={"requirements":12,"ux":10,"architecture":13,"planning":8,"build":30,"verify":15,"release":7,"operate":5}
LEADS={"requirements":"requirements-analyst","ux":"ux-ui-designer","architecture":"web-architect","planning":"planner",
"build":"frontend+api+db+auth+integrations","verify":"test+review+security+perf+a11y","release":"devops-engineer","operate":"monitoring-sre+documentation"}
GATES=["G1","G2","G3","G4","G5","G6"]
def load(): return json.loads(STATE.read_text(encoding="utf-8"))
def save(s): STATE.write_text(json.dumps(s,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def overall(s): return round(sum(s["stages"][k]["percent"]*w for k,w in WEIGHTS.items())/100,1)
def current(s):
    for k in WEIGHTS:
        if s["stages"][k]["status"]!="done": return k
    return "operate"
CSS="""*{box-sizing:border-box}body{margin:0;font-family:system-ui,Segoe UI,Roboto,sans-serif;color:#eef2ff;min-height:100vh;background:radial-gradient(900px 500px at 15% -10%,#4338ca55,transparent),radial-gradient(800px 500px at 90% 0,#0ea5e955,transparent),linear-gradient(160deg,#070b1a,#0b1026 55%,#120a2e);background-attachment:fixed}
.wrap{max-width:1120px;margin:0 auto;padding:2.2rem 1.2rem 3rem}.glass{background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14);border-radius:20px;backdrop-filter:blur(14px);box-shadow:0 18px 50px rgba(0,0,0,.45)}
.hero{display:flex;gap:2rem;align-items:center;padding:1.8rem;flex-wrap:wrap}h1{margin:.2rem 0;font-size:clamp(1.5rem,4vw,2.4rem)}
.sub{color:#a5b4fc;letter-spacing:.14em;text-transform:uppercase;font-size:.75rem}.meta{color:#c7d2fe;font-size:.92rem;line-height:1.7}
.ring{position:relative;width:170px;height:170px;flex:none}.ring svg{transform:rotate(-90deg)}.ring .val{position:absolute;inset:0;display:grid;place-items:center;font-size:2rem;font-weight:800}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:1rem;margin-top:1rem}.card{padding:1.2rem}
.card h2{margin:0;font-size:1.05rem;text-transform:capitalize}.agent{color:#94a3b8;font-size:.8rem;margin:.25rem 0 .8rem}
.bar{height:12px;background:rgba(255,255,255,.12);border-radius:99px;overflow:hidden}.fill{height:100%;border-radius:99px;background:linear-gradient(90deg,#6366f1,#22d3ee);box-shadow:0 0 14px #22d3ee88;animation:grow 1s ease both}
@keyframes grow{from{width:0}}.row{display:flex;justify-content:space-between;align-items:center;margin-top:.7rem;gap:.5rem;flex-wrap:wrap}
.pill{font-size:.72rem;font-weight:700;padding:.22rem .6rem;border-radius:99px;letter-spacing:.06em;text-transform:uppercase}
.done,.approved{background:#14532d;color:#86efac}.active{background:#1e3a8a;color:#93c5fd}.blocked,.rejected{background:#713f12;color:#fcd34d}
.todo,.pending{background:#334155;color:#cbd5e1}.changes_requested{background:#7c2d12;color:#fdba74}
.stage{color:#e0e7ff;font-size:.88rem}.upd{color:#94a3b8;font-size:.75rem}.pct{font-weight:800;font-size:1.15rem;float:right}
.gates{display:flex;gap:.6rem;flex-wrap:wrap;margin-top:1rem;padding:1.1rem 1.2rem}.gate{text-align:center;min-width:86px}.gate b{display:block}
.sample{border:1px dashed #f59e0b;color:#fcd34d;border-radius:12px;padding:.6rem 1rem;margin-bottom:1rem}
@media(max-width:560px){.hero{justify-content:center;text-align:center}}"""
def render(s,out=None,sample=False):
    ov=overall(s); circ=2*3.14159*74; dash=circ*ov/100; cards=""
    for i,(name,t) in enumerate(s["stages"].items(),1):
        cards+=f'<section class="card glass"><h2>{i}. {html.escape(name)}<span class="pct">{t["percent"]}%</span></h2><div class="agent">{html.escape(t.get("agent") or LEADS[name])}</div><div class="bar"><div class="fill" style="width:{t["percent"]}%"></div></div><div class="row"><span class="stage">{html.escape(t["detail"])}</span><span class="pill {html.escape(t["status"])}">{html.escape(t["status"])}</span></div><div class="upd">Updated: {html.escape(t["updated"] or "-")}</div></section>'
    gates="".join(f'<div class="gate"><b>{g}</b><span class="pill {html.escape(s["gates"][g]["status"])}">{html.escape(s["gates"][g]["status"])}</span><div class="upd">{html.escape(s["gates"][g].get("approver") or "")}</div></div>' for g in GATES)
    g=s.get("git") or {}; b=s.get("budget") or {}; tc=s.get("task_counts") or {}
    tasks=" · ".join(f"{k}: {v}" for k,v in tc.items()) or "no tasks yet"
    meta=(f'Lane: <b>{html.escape(s.get("lane") or "-")}</b> · Current stage: <b>{current(s)}</b><br>'
      f'Target repo (separate): {html.escape((s.get("target") or {}).get("repo") or "-")} · {html.escape((s.get("target") or {}).get("path") or "")}<br>'
      f'Tasks: {html.escape(tasks)}<br>Budget: {html.escape(str(b.get("used","-")))} / {html.escape(str(b.get("limit","-")))} {html.escape(b.get("unit",""))}<br>'
      f'Git: {html.escape(g.get("branch") or "-")} @ {html.escape(g.get("last_commit") or "-")} · checkpoint {html.escape(g.get("last_stage") or "-")} · pending push: {g.get("pending_push",False)}')
    banner='<div class="sample">SAMPLE PREVIEW — illustrative data, not real progress.</div>' if sample else ''
    doc=(f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
      f'<meta http-equiv="refresh" content="10"><title>{html.escape(s.get("project","project"))} — progress</title><style>{CSS}</style></head>'
      f'<body><main class="wrap">{banner}<section class="hero glass"><div class="ring"><svg width="170" height="170">'
      f'<circle cx="85" cy="85" r="74" fill="none" stroke="rgba(255,255,255,.14)" stroke-width="14"/>'
      f'<circle cx="85" cy="85" r="74" fill="none" stroke="#22d3ee" stroke-width="14" stroke-linecap="round" stroke-dasharray="{dash:.1f} {circ:.1f}"/></svg>'
      f'<div class="val">{ov}%</div></div><div><div class="sub">Agentic web development · 8 stages · 6 gates</div>'
      f'<h1>{html.escape(s.get("project","(no project yet)"))}</h1><div class="meta">{meta}</div></div></section>'
      f'<section class="gates glass" aria-label="Human gates">{gates}</section><div class="grid">{cards}</div></main></body></html>')
    (out or DASH).write_text(doc,encoding="utf-8"); return ov
def main(argv):
    if not argv: print(__doc__); return 1
    cmd=argv[0]; s=load()
    if cmd=="status":
        print(f"project={s.get('project')} lane={s.get('lane')} overall={overall(s)}% current={current(s)}")
        for k,t in s["stages"].items(): print(f"  {k}: {t['percent']}% {t['status']} — {t['detail']} ({t.get('agent') or LEADS[k]})")
        print("  gates:",", ".join(f"{g}={s['gates'][g]['status']}" for g in GATES)); print("  tasks:",s.get("task_counts")); return 0
    if cmd=="render": print(f"dashboard rendered, overall {render(s)}%"); return 0
    if cmd=="preview":
        p=copy.deepcopy(s)
        for i,k in enumerate(WEIGHTS): p["stages"][k].update(percent=min(100,max(0,100-i*18)),status="done" if i<3 else "active" if i==3 else "todo",detail="sample")
        p["gates"]["G1"].update(status="approved",approver="human"); p["gates"]["G2"].update(status="approved",approver="human")
        print(f"preview rendered, overall {render(p,ROOT/'dashboard-preview.html',sample=True)}%"); return 0
    if cmd=="update":
        stage,pct,detail,status=argv[1],float(argv[2]),argv[3],argv[4]
        if stage not in WEIGHTS or status not in ("todo","active","blocked","done") or not 0<=pct<=100: print("invalid update"); return 1
        s["stages"][stage].update(percent=pct,detail=detail,status=status,updated=now(),agent=argv[5] if len(argv)>5 else s["stages"][stage].get("agent"))
    elif cmd=="gate":
        if argv[1] not in GATES or argv[2] not in ("pending","approved","rejected","changes_requested"): print("invalid gate"); return 1
        s["gates"][argv[1]].update(status=argv[2],approver=argv[3] if len(argv)>3 else None,updated=now())
    elif cmd=="lane":
        if argv[1] not in ("express","standard","feature","critical"): print("invalid lane"); return 1
        s["lane"]=argv[1]
    elif cmd=="target": s["target"]={"repo":argv[1],"path":argv[2] if len(argv)>2 else ""}
    elif cmd=="budget": s["budget"]={"used":float(argv[1]),"limit":float(argv[2]),"unit":argv[3] if len(argv)>3 else "tokens"}
    elif cmd=="project": s["project"]=" ".join(argv[1:])
    else: print(__doc__); return 1
    save(s); render(s); print(f"ok overall={overall(s)}%"); return 0
if __name__=="__main__": sys.exit(main(sys.argv[1:]))
