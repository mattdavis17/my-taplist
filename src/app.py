
# Streamlit version
import streamlit as st
import json
import os

# Load taplist data
TAPLIST_PATH = os.path.join(os.path.dirname(__file__), "taplists/taplist.json")
with open(TAPLIST_PATH, "r") as f:
    taplist = json.load(f)

st.set_page_config(page_title="Beers On Tap", layout="wide")
st.title("Beers On Tap")

# Table header
cols = st.columns([1, 3, 2])
cols[0].markdown("** **")
cols[1].markdown("**Name & Description**")
cols[2].markdown("**ABV & IBU**")

for idx, beer in enumerate(taplist, start=1):
    cols = st.columns([1, 3, 2])
    # Column 1: Beer glass SVG with row number
    glass_svg = f'''
    <svg width="50" height="70" viewBox="0 0 50 70">
      <rect x="15" y="15" width="20" height="40" rx="8" fill="#f9d776" stroke="#c2a04a" stroke-width="2"/>
      <ellipse cx="25" cy="15" rx="10" ry="6" fill="#fffbe6"/>
      <text x="25" y="40" text-anchor="middle" font-size="18" fill="#333">{idx}</text>
    </svg>
    '''
    cols[0].markdown(f'<div style="text-align:center">{glass_svg}</div>', unsafe_allow_html=True)
    # Column 2: Name and description
    cols[1].markdown(f"**{beer['name']}**<br><span style='color:#444'>{beer['description']}</span>", unsafe_allow_html=True)
    # Column 3: ABV and IBU
    cols[2].markdown(f"<span style='font-size:1.2em;font-weight:bold'>{beer['abv']}</span> ABV<br><span style='color:#888'>IBU: {beer['ibu']}</span>", unsafe_allow_html=True)
