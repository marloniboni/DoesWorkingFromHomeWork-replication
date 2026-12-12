import streamlit as st

st.set_page_config(page_title="The Ctrip experiment", page_icon="☎")
st.title("Does working from home work?")
st.caption("Shanghai, 2010–2011 · Bloom, Liang, Roberts and Ying (2015)")

with st.container(border=True):
    st.subheader("What did Ctrip test?")
    st.write(
        "Ctrip assigned 249 call centre volunteers to two groups by birthday. "
        "One group worked from home four days a week. The other stayed in the "
        "office. Did working from home change how much they got done?"
    )
    st.metric("More calls answered by the home group", "+13%")
    st.write("Home workers spent more minutes working per shift and handled more calls per minute.")
