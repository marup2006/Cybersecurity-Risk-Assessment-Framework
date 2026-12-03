import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime
from risk_calculator import assess_answers, RISK_QUESTIONS
from recommendations import get_recommendations
from database import save_assessment, load_assessments

st.set_page_config(page_title="SME Cyber Risk Assessment", page_icon="🛡️", layout="wide")
st.title("🛡️ Cybersecurity Risk Assessment")
st.caption("A practical risk assessment framework for small and medium-sized businesses")

with st.sidebar:
    st.header("Business profile")
    business_name = st.text_input("Business name", "Demo Small Business")
    business_type = st.selectbox("Business type", ["Retail", "Education", "Healthcare", "Professional Services", "Manufacturing", "Other"])
    employee_count = st.number_input("Number of employees", min_value=1, max_value=10000, value=10)
    st.info("This tool provides an indicative assessment, not a formal security audit or certification.")

st.subheader("1. Security questionnaire")
st.write("Choose the option that best describes the business's current security practice.")
answers = {}
for q in RISK_QUESTIONS:
    answers[q["id"]] = st.radio(q["question"], q["options"], index=0, key=q["id"], horizontal=True)

if st.button("Assess cybersecurity risk", type="primary"):
    results = assess_answers(answers)
    score = results["score"]
    level = results["level"]
    st.session_state["assessment"] = {
        "business_name": business_name, "business_type": business_type,
        "employee_count": int(employee_count), "score": score, "level": level,
        "details": results["details"], "answers": answers
    }
    save_assessment(st.session_state["assessment"])

if "assessment" in st.session_state:
    data = st.session_state["assessment"]
    st.divider()
    st.subheader("2. Assessment results")
    c1, c2, c3 = st.columns(3)
    c1.metric("Overall risk score", f'{data["score"]}/100')
    c2.metric("Risk category", data["level"])
    c3.metric("Business", data["business_name"])
    st.progress(data["score"] / 100)
    st.caption("Higher scores indicate greater exposure based on the questionnaire responses.")
    detail_df = pd.DataFrame(data["details"])
    st.dataframe(detail_df, use_container_width=True, hide_index=True)
    fig = px.bar(detail_df, x="Risk area", y="Risk points", color="Risk points",
                 title="Risk contribution by security area")
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("3. Recommended mitigation actions")
    recs = get_recommendations(data["details"])
    for item in recs:
        st.markdown(f'**{item["priority"]} priority — {item["area"]}**')
        st.write(item["recommendation"])

    st.subheader("4. Save or export")
    export = detail_df.to_csv(index=False).encode("utf-8")
    st.download_button("Download risk assessment CSV", export,
                       file_name="risk_assessment_results.csv", mime="text/csv")

st.divider()
st.subheader("Assessment history")
history = load_assessments()
if history:
    hist_df = pd.DataFrame(history)
    st.dataframe(hist_df, use_container_width=True, hide_index=True)
else:
    st.caption("No saved assessments yet. Complete the questionnaire to create the first record.")

st.caption("Educational prototype. Validate findings with a qualified cybersecurity professional before making security decisions.")
