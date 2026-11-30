"""AtmoSync control centre."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import streamlit as st
st.set_page_config(page_title='AtmoSync | Cold-chain intelligence', page_icon='❄️', layout='wide', initial_sidebar_state='expanded')
from app.context import get_context
from app.views import discover
from app.design import theme, hero

theme()
ctx = get_context()
views = discover()
st.sidebar.title('AtmoSync')
st.sidebar.caption('Cold-chain analytics & decision support')
choice = st.sidebar.radio('Operations workspace', [v.TITLE for v in views], key='nav')
st.sidebar.divider()
st.sidebar.caption('Simulated dataset · Decision support prototype. Tableau integration via CSV exports.')
if choice == 'Overview':
    hero()
else:
    st.title(choice)
st.caption('Simulated sample data • Heuristic estimates, not validated spoilage predictions.')
next(v for v in views if v.TITLE == choice).render(ctx)
