"""Network visualization and multi-stop route optimization lab."""
from html import escape
import streamlit as st
from analytics.tsp import optimize, tour_length
TITLE, ORDER = 'Route Optimization Lab', 65

def graph(names,points,order,baseline):
    # Self-contained geographic schematic: no map service or browser network requests.
    xs=[p[1] for p in points]; ys=[p[0] for p in points]
    xy=[(85+630*(x-min(xs))/max(.1,max(xs)-min(xs)),65+300*(max(ys)-y)/max(.1,max(ys)-min(ys))) for x,y in zip(xs,ys)]
    def path(seq): return ' '.join(f'{xy[i][0]:.1f},{xy[i][1]:.1f}' for i in seq)
    parts=['<svg viewBox="0 0 800 430" style="width:100%;background:#122535;border-radius:14px" xmlns="http://www.w3.org/2000/svg">']
    for x in range(40,800,60): parts.append(f'<path d="M{x} 0V430" stroke="#294153" opacity=".5"/>')
    for y in range(20,430,50): parts.append(f'<path d="M0 {y}H800" stroke="#294153" opacity=".5"/>')
    parts.append(f'<polyline points="{path(baseline)}" fill="none" stroke="#fb923c" stroke-width="2" stroke-dasharray="7 7" opacity=".75"/><polyline points="{path(order)}" fill="none" stroke="#2dd4bf" stroke-width="4" stroke-linejoin="round"/>')
    for i,(x,y) in enumerate(xy):
        parts.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{"#facc15" if i==0 else "#2dd4bf"}" stroke="#0b1420" stroke-width="2"/><text x="{x}" y="{y+4}" fill="#0b1420" text-anchor="middle" font-size="11" font-weight="bold">{order.index(i)+1}</text><text x="{x}" y="{y-18}" text-anchor="middle" fill="#e7f0f7" font-size="12">{escape(names[i])}</text>')
    parts.append('</svg>'); st.markdown(''.join(parts),unsafe_allow_html=True)

def render(ctx):
    st.caption('Experimental multi-stop delivery planning • Traveling Salesperson Problem (TSP) • Separate from single-shipment arbitrage.')
    loc=ctx['r']['locations'].set_index('location_id'); markets=loc[loc.is_market.astype(str).str.lower().eq('true')].index.tolist(); origins=[i for i in loc.index if i not in markets]
    a,b=st.columns([1,2]); depot=a.selectbox('Starting and ending depot',origins,format_func=lambda i:loc.loc[i,'name']); stops=b.multiselect('Delivery markets (visit each once)',markets,default=markets[:5],format_func=lambda i:loc.loc[i,'name'])
    if not stops: st.info('Select at least one market.'); return
    ids=[depot]+stops; names=[loc.loc[i,'name'] for i in ids]; pts=[(float(loc.loc[i,'latitude']),float(loc.loc[i,'longitude'])) for i in ids]; baseline=list(range(len(ids)))+[0]
    order,km=optimize(pts); before=tour_length(pts,baseline); saved=max(0,before-km)
    for c,(lab,val) in zip(st.columns(3), [('Input-order tour',f'{before:,.0f} km'),('Optimal closed tour',f'{km:,.0f} km'),('Distance reduction',f'{saved:,.0f} km ({100*saved/before if before else 0:.1f}%)')]): c.metric(lab,val)
    st.markdown('**🟢 Optimized tour · 🟠 Dashed input-order tour · 🟡 Depot**')
    graph(names,pts,order,baseline)
    st.markdown('**Visit sequence:** '+' → '.join(names[i] for i in order))
    st.info('Held–Karp dynamic programming evaluates subsets of visited cities. It finds the exact shortest closed tour for the selected great-circle distance model.')
    st.caption('Schematic coordinates, not road navigation. No traffic, time windows, capacity or spoilage constraints; the route is not a dispatch recommendation. Savings depend on the selected input-order baseline.')
    with st.expander('Algorithm and complexity'):
        st.write('State DP[S,j] = minimum distance from depot through subset S ending at j. Transition: min over i in S excluding j of DP[S without j,i] + distance(i,j). Add the return-to-depot leg and reconstruct predecessors. Time O(n² 2ⁿ), space O(n 2ⁿ).')
