import streamlit as st

#Header and Summary box

st.set_page_config(page_title="The Ctrip experiment", page_icon="☎")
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

from io import StringIO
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

st.header("When did the groups pull apart?")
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

st.line_chart(shown, color=["#00685c", "#a84b22"],
              x_label="Week", y_label="Average calls per worker")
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
st.header("Was the gain already visible in the first 12 weeks?")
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

st.header("How would you defend the result?")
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

#Optional game
with st.expander("Optional game · Make sure the home worker actually works"):
    if "nudges" not in st.session_state:
        st.session_state.nudges = 0

    def nudge():
        st.session_state.nudges += 1

    def restart():
        st.session_state.nudges = 0

    if st.session_state.nudges < 5:
        st.write("Click the sleeping worker five times to start the shift.")
        st.button("🛌  Nudge the sleeping worker", on_click=nudge)
        st.caption(f"{st.session_state.nudges} of 5 nudges")
    else:
        st.subheader("🧑‍💻  Headset on. The shift has started!")
        st.button("Play again", on_click=restart)
