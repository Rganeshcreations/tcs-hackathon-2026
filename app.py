from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from src.data_pipeline import journey_summary, load_events
from src.friction_engine import detect_frictions

ROOT = Path(__file__).parent
SAMPLE_PATH = ROOT / "data" / "sample_events.csv"

st.set_page_config(page_title="Journey Friction Assistant", page_icon="🛒", layout="wide")
st.title("🛒 Customer Journey Friction & Recovery Assistant")
st.caption("Evidence-backed signals and practical recovery suggestions. Demo data is synthetic.")

with st.sidebar:
    st.header("Data")
    uploaded = st.file_uploader("Upload customer journey CSV", type=["csv"])
    st.caption("Required: event_id, customer_id, session_id, event_time, event_type")
    use_sample = st.button("Load sample dataset", use_container_width=True)

try:
    if uploaded is not None:
        events, validation = load_events(uploaded)
        source_label = "Uploaded dataset"
    else:
        events, validation = load_events(SAMPLE_PATH)
        source_label = "Synthetic sample dataset"
except Exception as exc:
    st.error(f"Could not load data: {exc}")
    st.stop()

if events.empty:
    st.warning("No valid event rows were found. Check the required columns and timestamps.")
    st.stop()

findings = detect_frictions(events)
summary = journey_summary(events)
sessions = int(events["session_id"].nunique())
customers = int(events["customer_id"].nunique())
payment_count = sum(x["friction_type"] == "Payment failure" for x in findings)
cart_count = sum(x["friction_type"] == "Cart abandonment" for x in findings)

st.info(f"Data source: **{source_label}** · {validation['rows_accepted']} valid events · "
        f"{validation['rows_rejected']} rejected rows")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Customers", customers)
c2.metric("Sessions", sessions)
c3.metric("Payment failures", payment_count)
c4.metric("Cart abandonment signals", cart_count)

left, right = st.columns(2)
with left:
    st.subheader("Customer journey")
    fig = px.bar(summary, x="journey_stage", y="sessions", text="sessions",
                 labels={"journey_stage": "Journey stage", "sessions": "Sessions"})
    fig.update_layout(xaxis_title=None, yaxis_title="Distinct sessions")
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Friction overview")
    if findings:
        friction_counts = pd.DataFrame(findings).groupby("friction_type").size().reset_index(name="signals")
        fig2 = px.pie(friction_counts, names="friction_type", values="signals", hole=0.45)
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.success("No supported friction signals found in this dataset.")

st.subheader("Detected friction and recovery actions")
if findings:
    view = pd.DataFrame(findings)
    st.dataframe(
        view[["friction_type", "customer_id", "session_id", "journey_stage",
              "severity", "explanation", "recommended_action"]],
        use_container_width=True, hide_index=True
    )
    with st.expander("Inspect evidence and limitations"):
        for index, item in enumerate(findings, start=1):
            st.markdown(f"**{index}. {item['friction_type']} — {item['session_id']}**")
            st.write("Evidence:", item["evidence"])
            st.write("Limitations:", item["confidence_or_limitations"])
else:
    st.success("No friction findings to display.")

with st.expander("Data quality report"):
    st.json(validation)

st.caption("Signals are rule-based, not trained ML predictions. A session without a purchase event "
           "is an abandonment signal, not proof of the reason or proof that no later purchase occurred.")
