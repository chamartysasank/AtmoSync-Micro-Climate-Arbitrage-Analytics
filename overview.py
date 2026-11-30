"""Visual-first executive overview, preserving source data in drill-downs."""
import streamlit as st
from app.design import COLORS, status_style, decision_card
TITLE, ORDER = 'Overview', 10

def render(ctx):
    r=ctx['r']; k=r['kpis'].iloc[0]; sr=r['shipment_risk']; rec=r['recs']
    for col,(label,key) in zip(st.columns(6), [('Containers','total_containers'),('Healthy','healthy_containers'),('At risk','at_risk_containers'),('Critical','critical_alerts'),('Reroute opportunities','arbitrage_opportunities'),('Estimated benefit','estimated_benefit_usd')]):
        col.metric(label, ('$' if key=='estimated_benefit_usd' else '')+f'{k[key]:,.0f}')
    a,b=st.columns([1,2])
    with a:
        st.subheader('Priority decisions')
        rr=rec[rec.recommended_action=='REROUTE']
        if rr.empty: st.success('No qualifying reroutes')
        for x in rr.itertuples(): decision_card(x.container_id, f'{x.original_destination} → {x.best_alternative}', x.best_benefit_usd)
        counts=sr.risk_category.value_counts()
        for cat in ['CRITICAL','HIGH','MEDIUM','LOW']:
            st.markdown(f'<span style="color:{COLORS[cat]};font-weight:700">● {cat}</span> &nbsp; {int(counts.get(cat,0))}',unsafe_allow_html=True)
    with b:
        st.subheader('Fleet risk profile')
        for x in sr.sort_values('risk_score',ascending=False).itertuples():
            st.markdown(f'<div style="display:flex;align-items:center;gap:12px;margin:7px 0"><span style="width:70px;font-size:12px">{x.container_id}</span><div style="flex:1;background:#263b4b;border-radius:4px;height:13px"><div style="width:{max(0,min(100,x.risk_score))}%;height:13px;background:{COLORS.get(x.risk_category,"#64748b")};border-radius:4px"></div></div><span style="width:105px;font-size:12px;color:{COLORS.get(x.risk_category,"#64748b")}">{x.risk_score:.1f} · {x.risk_category}</span></div>',unsafe_allow_html=True)
    st.divider()
    st.subheader('Shipment decision explorer')
    cid=st.selectbox('Inspect container', list(sr.sort_values('risk_score',ascending=False).container_id),key='ov_cid')
    s=sr.set_index('container_id').loc[cid]; x=rec.set_index('container_id').loc[cid]
    for c,(label,val) in zip(st.columns(4), [('Risk score',f'{s.risk_score:.1f}/100'),('Quality window',f'{s.quality_window_hours:.2f} h'),('Transit time',f'{s.hours_to_destination:.2f} h'),('Slack',f'{s.slack_hours:.2f} h')]): c.metric(label,val)
    st.markdown(f'**{x.original_destination} → {x.best_alternative}** · Decision: **{x.recommended_action}**')
    opts=r['options'][r['options'].container_id==cid].sort_values('net_value_usd',ascending=False)
    st.bar_chart(opts.set_index('market_id')['net_value_usd'], color='#2dd4bf')
    with st.expander('Detailed shipment risk and recommendations'):
        cats=st.multiselect('Risk category',list(COLORS)[:4],default=list(COLORS)[:4])
        st.dataframe(status_style(sr[sr.risk_category.isin(cats)][['risk_rank','shipment_id','container_id','risk_score','risk_category','quality_window_hours','hours_to_destination','slack_hours']].round(2)),use_container_width=True,hide_index=True)
        st.dataframe(status_style(rec.round(2)),use_container_width=True,hide_index=True)
        st.dataframe(opts.round(2),use_container_width=True,hide_index=True)
    with st.expander('Historical market prices (simulated)'):
        st.line_chart(r['market_comparison'].pivot_table(index='price_date',columns='market_id',values='price_modal_usd_kg'))
