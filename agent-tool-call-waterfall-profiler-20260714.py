#!/usr/bin/env python
import argparse, json, sys, statistics
from datetime import datetime

def parse_ts(v):
    if isinstance(v,(int,float)): return float(v)
    if v is None or v == '': return None
    s=str(v).replace('Z','+00:00')
    try: return datetime.fromisoformat(s).timestamp()
    except Exception: return None

def load(path):
    events=[]
    for i,line in enumerate(open(path,encoding='utf-8'),1):
        line=line.strip()
        if not line: continue
        obj=json.loads(line); obj['_line']=i; events.append(obj)
    return events

def profile(events, budget):
    starts={}; rows=[]; total_cost=0.0
    for e in events:
        typ=e.get('event') or e.get('type')
        cid=str(e.get('call_id') or e.get('id') or e.get('tool_call_id') or e.get('_line'))
        if typ in ('tool_start','start'):
            starts[cid]=e
        elif typ in ('tool_end','end','tool_result'):
            s=starts.get(cid,{})
            st=parse_ts(s.get('ts', s.get('time', s.get('timestamp'))))
            en=parse_ts(e.get('ts', e.get('time', e.get('timestamp'))))
            dur=e.get('duration_ms')
            if dur is None and st is not None and en is not None: dur=(en-st)*1000
            cost=float(e.get('cost_usd') or e.get('cost') or 0)
            total_cost+=cost
            rows.append({'tool': e.get('tool') or s.get('tool') or 'unknown','call_id':cid,'duration_ms':round(float(dur or 0),1),'cost_usd':cost,'status':e.get('status','ok')})
    rows.sort(key=lambda r:r['duration_ms'], reverse=True)
    maxd=max([r['duration_ms'] for r in rows] or [1])
    lines=['# Agent Tool Call Waterfall','',f'Total calls: {len(rows)}',f'Total cost: ${total_cost:.4f}',f'Budget: ${budget:.4f}',f'Budget status: {"OVER" if total_cost>budget else "OK"}','', '| Tool | Call | ms | cost | bar | status |','|---|---:|---:|---:|---|---|']
    for r in rows:
        bar='█'*max(1,int((r['duration_ms']/maxd)*24)) if rows else ''
        lines.append(f"| {r['tool']} | {r['call_id']} | {r['duration_ms']:.1f} | ${r['cost_usd']:.4f} | {bar} | {r['status']} |")
    return '\n'.join(lines)

def main(argv=None):
    p=argparse.ArgumentParser(description='Profile agent JSONL tool calls as a latency/cost waterfall.')
    p.add_argument('jsonl'); p.add_argument('--budget',type=float,default=1.0)
    a=p.parse_args(argv); print(profile(load(a.jsonl), a.budget))
if __name__=='__main__': main()
