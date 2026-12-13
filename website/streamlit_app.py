import streamlit as st

#Header and Summary box

st.set_page_config(page_title="Does working from home work? - The Ctrip experiment", page_icon="☎")
st.title("Does working from home work?")
st.caption(
    "Shanghai, 2010–2011 · [Bloom, Liang, Roberts and Ying (2015)](https://doi.org/10.1093/qje/qju032)"
)

with st.container(border=True):
    st.subheader("What did Ctrip test?")
    st.write(
        "Ctrip assigned 249 call centre volunteers to two groups by birthday. "
        "One group worked from home four days a week. The other stayed in the "
        "office. Did working from home change how much they got done?"
    )
    st.metric("More calls answered by the home group", "+13%")
    st.write("Home workers spent more minutes working per shift and handled more calls per minute.")

# Jump links go immediately below the summary, outside its container.
st.html("""
<nav class="study-jumps" aria-label="Jump to a section">
    <strong>Jump to</strong>
    <a href="#weekly-calls" target="_self">Weekly calls</a>
    <a href="#results" target="_self">Results table</a>
    <a href="#exam-questions" target="_self">Exam questions</a>
    <a href="#game" target="_self">Mini-game</a>
</nav>
<style>
.study-jumps { display:flex; flex-wrap:wrap; align-items:center; gap:.45rem; }
.study-jumps strong { font-size:.9rem; margin-right:.25rem; }
.study-jumps a {
    color:inherit; border:1px solid currentColor; border-radius:999px;
    padding:.25rem .8rem; font-size:.9rem; text-decoration:none;
}
.study-jumps a:hover, .study-jumps a:focus-visible {
    background:#17675c; border-color:#17675c; color:white;
}
:is(#weekly-calls, #results, #exam-questions, #game) { scroll-margin-top:5rem; }
</style>
""")

from io import StringIO
import altair as alt
import pandas as pd

#Block of weekly Data
weekly_csv = """Week,Home,Office
2010-01-11,497.280,503.167
2010-01-18,531.288,528.389
2010-01-25,463.719,485.860
2010-02-01,472.912,482.140
2010-02-08,451.561,430.393
2010-02-15,513.018,485.667
2010-02-22,435.831,463.175
2010-03-01,473.051,432.397
2010-03-08,480.579,446.518
2010-03-15,496.983,479.455
2010-03-22,510.267,498.732
2010-03-29,498.881,522.420
2010-04-05,457.721,445.278
2010-04-12,488.738,501.500
2010-04-19,514.754,517.278
2010-04-26,522.780,507.200
2010-05-03,417.375,424.083
2010-05-10,436.015,472.667
2010-05-17,477.333,485.050
2010-05-24,438.444,480.691
2010-05-31,414.613,442.446
2010-06-07,495.047,516.964
2010-06-14,423.219,432.161
2010-06-21,441.016,429.456
2010-06-28,455.891,447.768
2010-07-05,458.683,483.579
2010-07-12,478.508,473.842
2010-07-19,441.672,448.590
2010-07-26,484.062,470.066
2010-08-02,408.938,452.517
2010-08-09,450.682,468.458
2010-08-16,445.227,453.633
2010-08-23,369.265,403.985
2010-08-30,360.545,397.156
2010-09-06,412.746,462.016
2010-09-13,464.095,500.889
2010-09-20,393.164,421.206
2010-09-27,494.000,477.016
2010-10-04,351.136,353.871
2010-10-11,442.446,479.656
2010-10-18,434.636,449.246
2010-10-25,370.516,395.541
2010-11-01,356.770,370.450
2010-11-08,335.433,361.103
2010-11-15,350.090,388.034
2010-11-22,357.111,383.967
2010-11-29,349.109,412.169
2010-12-06,397.419,406.121
2010-12-13,421.585,420.418
2010-12-20,404.469,393.930
2010-12-27,370.431,362.630
2011-01-03,382.547,361.080
2011-01-10,503.951,458.240
2011-01-17,463.328,450.630
2011-01-24,406.452,385.000
2011-01-31,391.159,318.435
2011-02-07,432.762,395.452
2011-02-14,411.516,377.067
2011-02-21,435.623,390.319
2011-02-28,436.783,404.116
2011-03-07,463.770,396.795
2011-03-14,441.217,413.737
2011-03-21,441.804,434.721
2011-03-28,479.807,426.805
2011-04-04,432.672,374.256
2011-04-11,515.915,450.311
2011-04-18,513.714,444.047
2011-04-25,524.460,499.048
2011-05-02,429.380,402.659
2011-05-09,448.648,383.318
2011-05-16,460.109,469.194
2011-05-23,440.250,383.415
2011-05-30,442.161,408.537
2011-06-06,428.909,390.143
2011-06-13,437.236,426.073
2011-06-20,425.745,389.200
2011-06-27,442.625,438.615
2011-07-04,478.500,456.421
2011-07-11,485.648,505.333
2011-07-18,491.132,469.838
2011-07-25,497.558,461.100
2011-08-01,496.926,479.821
2011-08-08,491.654,473.361
2011-08-15,483.604,470.833
"""
weekly = pd.read_csv(StringIO(weekly_csv), parse_dates=["Week"]).set_index("Week")

st.header("When did the groups pull apart?", anchor="weekly-calls")
st.write(
    "Before the experiment, everyone worked in the office. "
    "The lines group workers by their eventual assignment. "
    "Home working began in the week of 6 December 2010."
)

period = st.radio("Which weeks would you like to see?", ["All weeks", "Before", "During"],
                  horizontal=True)
shown = weekly
if period == "Before":
    shown = weekly[weekly.index < "2010-11-29"]
elif period == "During":
    shown = weekly[weekly.index >= "2010-12-06"]

# st.line_chart started the y-axis at -200, which flattened both lines.
# Altair lets the axis start near the data instead of at zero.
long = shown.reset_index().melt("Week", var_name="Group", value_name="Calls")
nearest = alt.selection_point(nearest=True, on="pointerover", fields=["Week"], empty=False)
lines = alt.Chart(long).mark_line().encode(
    x=alt.X("Week:T", title="Week", axis=alt.Axis(format="%b %Y")),
    y=alt.Y("Calls:Q", title="Average calls per worker", scale=alt.Scale(zero=False)),
    color=alt.Color("Group:N", title=None,
                    scale=alt.Scale(domain=["Home", "Office"], range=["#00685c", "#a84b22"]),
                    legend=alt.Legend(orient="bottom")),
)
points = lines.mark_point(filled=True).encode(
    opacity=alt.condition(nearest, alt.value(1), alt.value(0)),
    tooltip=[alt.Tooltip("Week:T", format="%d %b %Y"), "Group:N", alt.Tooltip("Calls:Q", format=".1f")],
).add_params(nearest)
st.altair_chart(lines + points)
st.caption(
    "Each point is an average among workers with a recorded call count that week. "
    "The 29 November transition week appears only in All weeks. "
    "Source: group replication of Figure VI."
)
week = st.select_slider("Inspect a week", options=shown.index.strftime("%Y-%m-%d").tolist(),
                        key=f"inspect_{period}")
home, office = st.columns(2)
home.metric("Home · calls per worker", f"{shown.loc[week, 'Home']:.1f}")
office.metric("Office · calls per worker", f"{shown.loc[week, 'Office']:.1f}")

#results table and a switch for the time window
st.header("Was the gain already visible in the first 12 weeks?", anchor="results")
st.write(
    "Here we compare changes in overall performance for the two groups. "
    "Both estimates include the same weeks before the experiment."
)

#results from PS3, Table 5
results = pd.DataFrame({
    "Measure": [
        "Estimated gain (SD)", "Employee-clustered standard error",
        "95% confidence interval (SD)", "Employees", "Weeks including baseline",
        "Employee-week observations",
    ],
    "Full experiment": ["0.2324", "0.0628", "0.1087 to 0.3560", "249", "85", "17,806"],
    "First 12 weeks": ["0.1923", "0.0857", "0.0234 to 0.3611", "249", "60", "13,018"],
}).set_index("Measure")

window = st.radio("Show results for", ["Compare both", "Full experiment", "First 12 weeks"],
                  horizontal=True)
if window == "Compare both":
    st.table(results)
else:
    st.table(results[[window]])

st.caption(
    "The full estimate is about a quarter of a "
    "standard deviation in overall performance. The 13% headline comes from a "
    "separate analysis of calls answered. The early estimate is less precise."
)

#exam-style questions

st.header("How would you defend the result?", anchor="exam-questions")
st.write("Try each question before opening the suggested answer.")

with st.expander("1. What does 0.2324 mean? How does it relate to the 13% headline?"):
    st.write(
        "The change in overall performance was 0.2324 standard deviations higher "
        "for the group assigned home. The 13% figure measures a change in calls "
        "answered. The two outcomes use different units."
    )

with st.expander("2. Why use a birthday rule? What do the two fixed effects add?"):
    st.write(
        "If workers chose where to work, home and office workers might differ "
        "in motivation or home conditions. The birthday rule makes the groups "
        "comparable on average at assignment. Employee fixed effects absorb "
        "stable worker differences. Week fixed effects absorb shocks shared "
        "by both groups, such as busy travel weeks."
    )
    st.latex(r"Y_{i,t}=\alpha(\mathrm{Treat}_i\times\mathrm{Experiment}_t)+\beta_t+\gamma_i+\varepsilon_{i,t}")
    st.write("Here α is the effect of being assigned to work from home.")

with st.expander("3. More office workers quit. Does the early estimate reveal the direction of bias?"):
    st.write(
        "In the office group, 41 of 118 workers quit, compared with 21 of 131 "
        "in the home group. If lower performers leave the office group, its "
        "remaining average can rise. Fixed effects already absorb stable "
        "performance differences. Bias can still arise if quitting is related "
        "to changes in performance or to different treatment effects. "
        "Learning could also change performance over time. The shorter window "
        "cannot isolate the effect of quitting, and the difference between "
        "the two overlapping estimates was not formally tested."
    )

st.markdown(
    "[Read the paper](https://doi.org/10.1093/qje/qju032) · "
    "[See the group's replication code](https://github.com/marloniboni/DoesWorkingFromHomeWork-replication)"
)

# Optional game. Each entry gives the current scene and the next button label.
st.header("The 8 a.m. shift", anchor="game")
st.caption("Optional mini-game · Click the worker or the room five times to start the shift.")

shift_stages = [
    ("Fast asleep", "Ring the alarm"),
    ("One eye open", "Open the curtains"),
    ("Sitting up", "Feet on the floor"),
    ("Out of bed", "Grab the headset"),
    ("Headset on", "Answer the first call"),
    ("First call answered. The shift has started!", "Play again"),
]

if "nudges" not in st.session_state:
    st.session_state.nudges = 0

def next_scene():
    # The next click after the last scene starts a fresh game.
    if st.session_state.nudges == len(shift_stages) - 1:
        st.session_state.nudges = 0
    else:
        st.session_state.nudges += 1

# Embedded PNG with six equally sized pictures stacked vertically, from bed to desk.
# Keeping the artwork here lets you paste the entire app into Streamlit Playground.
room_art = (
    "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"
    "xzIAAAAASUVORK5CYII="
)

step = st.session_state.nudges
last_step = len(shift_stages) - 1
status, action = shift_stages[step]

# The picture is part of a native Streamlit button. Its label and keyboard
# controls also work without the artwork. CSS only styles this game's button.
st.html(f"""
<style>
.st-key-shift_scene button {{
    display:flex; flex-direction:column; align-items:center; gap:0;
    width:100%; height:auto; padding:0 0 .45rem; overflow:hidden;
    color:#fff9e9; background:#204c49; border:2px solid #315952; border-radius:.7rem;
}}
.st-key-shift_scene button::before {{
    content:""; display:block; width:100%; aspect-ratio:256 / 96; margin-bottom:.45rem;
    background-image:url("data:image/png;base64,{room_art}");
    background-size:100% {len(shift_stages) * 100}%;
    background-position:center {100 * step / last_step}%;
    background-repeat:no-repeat; image-rendering:pixelated;
}}
.st-key-shift_scene button:hover {{ background:#29625b; color:white; border-color:#429688; }}
.st-key-shift_scene button:focus-visible {{ outline:3px solid #cd882f; outline-offset:3px; }}
.st-key-shift_scene button:active::before {{ filter:brightness(1.07); }}
</style>
""")

with st.container(key="shift_scene"):
    st.button(action, key="advance_shift", on_click=next_scene, use_container_width=True)
st.progress(step / last_step, text=f"{step} of {last_step} nudges · {status}")
