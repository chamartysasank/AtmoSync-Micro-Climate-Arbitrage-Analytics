"""Build a dependency-light, self-contained HTML snapshot from actual sample analytics."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from html import escape
import pandas as pd
from common.config import load_settings, ROOT
from analytics.pipeline import run_pipeline
from analytics.anomaly import detect_anomalies
from analytics.health import current_health, health_timeline
from analytics.forecast import forecast_risk
from analytics.routes import compare_routes, recommend_routes, load_profiles
from analytics.market import load_price_datasets, latest_comparison, arbitrage_margins
from analytics.alert_center import collect_candidates
from simulator.lab import resolve_params, compare_scenarios
from analytics.reporting import build_report, export_pdf, export_csv_bundle

c=load_settings(); r=run_pipeline(c); k=r['kpis'].iloc[0]; q=r['quality']; prices=load_price_datasets(c)['sample_simulated']; an=detect_anomalies(r['raw'],c); health=current_health(health_timeline(r['readings'],c)); forecast=forecast_risk(r['readings'],r['status'],c); routes=recommend_routes(compare_routes(r['status'],r['locations'],load_profiles(c),prices,c),c)
sections=[]
def table(df,cols=None):
    if cols: df=df[[x for x in cols if x in df.columns]]
    return '<div class="scroll">'+df.round(2).to_html(index=False,escape=True,classes='data',border=0)+'</div>'
def section(title,body):
    sections.append((title,body))
labels=[('Containers',int(k.total_containers)),('Healthy',int(k.healthy_containers)),('At risk',int(k.at_risk_containers)),('Critical',int(k.critical_alerts)),('Reroutes',int(k.arbitrage_opportunities)),('Estimated benefit',f'${k.estimated_benefit_usd:,.0f}')]
section('Overview','<div class="metrics">'+''.join(f'<article><small>{a}</small><strong>{b}</strong></article>' for a,b in labels)+'</div><h3>Shipment risk</h3>'+table(r['shipment_risk'],['container_id','shipment_id','risk_category','risk_score','quality_window_hours','hours_to_destination','slack_hours'])+'<h3>Arbitrage recommendations</h3>'+table(r['recs']))
# Inline SVG temperature chart for each container, selected through native details.
def chart(g):
    vals=g['temperature_c'].dropna().astype(float).tolist(); lo=min(5,min(vals)); hi=max(13,max(vals)); span=max(hi-lo,1); pts=' '.join(f'{40+i*620/max(len(vals)-1,1):.1f},{175-(v-lo)*145/span:.1f}' for i,v in enumerate(vals)); y=lambda v:175-(v-lo)*145/span
    return f'<svg viewBox="0 0 700 200" role="img" aria-label="Temperature readings in Celsius"><rect x="40" y="{y(13)}" width="620" height="{y(5)-y(13)}" fill="#d7f5df"/><text x="4" y="{y(13)+4}">13°</text><text x="4" y="{y(5)+4}">5°</text><polyline points="{pts}" fill="none" stroke="#087e91" stroke-width="2.5"/><text x="40" y="195">First reading</text><text x="570" y="195">Last reading</text></svg>'
section('Shipment monitoring','<p>Green band: 5–13°C sample storage range. Expand a container.</p>'+''.join(f'<details {"open" if cid=="CNT-009" else ""}><summary>{escape(str(cid))}</summary>{chart(g)}{table(g.tail(10),["container_id","event_ts","temperature_c","humidity_pct","vibration_g"])}</details>' for cid,g in r['readings'].groupby('container_id')))
section('Anomaly detection',table(an))
section('Shipment health',table(health))
section('Risk forecasting','<p>Heuristic scenario projections, not validated predictions.</p>'+table(forecast))
section('Route intelligence',table(routes))
section('Market analytics','<h3>Latest simulated prices</h3>'+table(latest_comparison(prices))+'<h3>Margin comparison</h3>'+table(arbitrage_margins(prices,r['locations'],c)))
section('Alert candidates','<p>Computed candidates only; acknowledgement and persistence require the full app.</p>'+table(collect_candidates(r,c)))
section('Data quality',f'<h3>{q.summary["overall_score"]:.2f}/100 — {q.summary["status"]}</h3>'+table(r['cleaning_stats'])+table(q.by_container)+table(q.issues))
section('Simulation scenarios','<p>Precomputed using the actual simulator. Open a scenario to compare against normal.</p>'+''.join(f'<details><summary>{escape(p)}</summary>{table(compare_scenarios(resolve_params("normal",c),resolve_params(p,c),r["locations"],c)["table"])}</details>' for p in c['simulation_lab']['presets'] if p!='normal'))
rep=build_report(r,c); out=ROOT/'reports'/'exports'; export_csv_bundle(rep,out); export_pdf(rep,c,out/'mid_review_sample_report.pdf')
section('Reports','<p><a href="reports/exports/mid_review_sample_report.pdf">Open freshly generated sample executive report (PDF)</a></p>'+table(rep.kpis))
section('Verification','<p>This snapshot ran the pandas analytics and simulator locally. It does not execute DuckDB, dbt, Kafka, Snowflake, Tableau or Streamlit. System monitoring and stateful alerts require the full application. See MID_REVIEW_VALIDATION.md.</p>')
nav=''.join(f'<button onclick="show({i})">{escape(t)}</button>' for i,(t,_) in enumerate(sections)); body=''.join(f'<section id="s{i}" {"hidden" if i else ""}><h2>{escape(t)}</h2>{b}</section>' for i,(t,b) in enumerate(sections))
html='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>AtmoSync | Offline review</title><style>*{box-sizing:border-box}body{margin:0;background:#f3f6fa;color:#173047;font:15px system-ui,sans-serif}header{background:#12364b;color:white;padding:24px 5vw}header h1{margin:0;font-size:30px}header p{margin-bottom:0}main{max-width:1500px;margin:auto;padding:24px}nav{display:flex;flex-wrap:wrap;gap:7px;margin-bottom:24px}button{background:white;border:1px solid #b7cbd6;padding:9px 12px;border-radius:7px;color:#173047;cursor:pointer}button:hover{background:#dff1f4}.metrics{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:12px}article,details{background:white;border:1px solid #d9e4eb;padding:16px;border-radius:9px;margin-bottom:12px}small{display:block;color:#526e80}strong{display:block;font-size:28px;margin-top:8px}.scroll{overflow:auto;max-height:540px;background:white;margin:12px 0;border:1px solid #d9e4eb;border-radius:8px}table{border-collapse:collapse;width:100%;font-size:13px;text-align:left}td,th{padding:9px;white-space:nowrap;border-bottom:1px solid #e3ebef}th{background:#e2edf2;position:sticky;top:0}summary{cursor:pointer;font-weight:bold}svg{display:block;width:100%;max-width:850px}svg text{font-size:11px;fill:#526e80}a{color:#087e91}input{padding:10px;width:100%;max-width:400px;border:1px solid #b7cbd6;border-radius:6px;margin-bottom:15px}</style><header><h1>AtmoSync / Control center</h1><p>OFFLINE SNAPSHOT · SIMULATED DATA · Heuristic estimates, not validated predictions</p></header><main><nav>'''+nav+'''</nav><input id="filter" placeholder="Filter visible table rows (e.g. CNT-009)" oninput="filterRows()" aria-label="Filter table rows">'''+body+'''</main><script>function show(i){document.querySelectorAll('section').forEach((s,j)=>s.hidden=i!==j);document.getElementById('filter').value='';filterRows()}function filterRows(){const q=document.getElementById('filter').value.toLowerCase();document.querySelectorAll('section:not([hidden]) tbody tr').forEach(r=>r.hidden=!r.textContent.toLowerCase().includes(q))}</script></html>'''
(ROOT/'OFFLINE_DEMO.html').write_text(html,encoding='utf-8'); print('Offline demo and report created')
