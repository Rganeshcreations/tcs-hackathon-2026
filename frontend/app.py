from pathlib import Path

import pandas as pd
import plotly.express as px
import requests
import streamlit as st

from backend.config import get_settings
from src.data_pipeline import journey_summary, load_events
from src.friction_engine import detect_frictions

ROOT = Path(__file__).resolve().parent.parent
SAMPLE_PATH = ROOT / "data" / "sample_events.csv"
BACKEND_URL = get_settings().backend_url


def analyze_via_backend(uploaded=None) -> tuple[dict | None, str | None]:
    try:
        if uploaded is None:
            response = requests.get(f"{BACKEND_URL}/analyze/sample", timeout=10)
        else:
            response = requests.post(
                f"{BACKEND_URL}/analyze/upload",
                files={"file": (uploaded.name, uploaded.getvalue(), "text/csv")},
                timeout=20,
            )
        if response.ok:
            return response.json(), None
        return None, f"Backend rejected the data: {response.text}"
    except requests.RequestException as exc:
        return None, f"Backend unavailable: {exc}"


def fallback_analysis(uploaded=None) -> tuple[dict | None, str | None]:
    try:
        if uploaded is not None:
            events, validation = load_events(uploaded)
            source_label = "Uploaded dataset"
        else:
            events, validation = load_events(SAMPLE_PATH)
            source_label = "Synthetic sample dataset"
        if events.empty:
            return {
                "source": source_label,
                "validation": validation,
                "summary": [],
                "findings": [],
                "events": [],
            }, "Local fallback used; MySQL persistence is unavailable."
        findings = detect_frictions(events)
        return {
            "source": source_label,
            "validation": validation,
            "summary": journey_summary(events).to_dict(orient="records"),
            "findings": findings,
            "events": events.to_dict(orient="records"),
        }, "Local fallback used; MySQL persistence is unavailable."
    except Exception as exc:
        return None, f"Could not process the dataset: {exc}"


def main() -> None:
    st.set_page_config(page_title="Journey Friction Assistant", page_icon="🛒", layout="wide")
    st.title("🛒 Customer Journey Friction & Recovery Assistant")
    st.caption("Evidence-backed signals and practical recovery suggestions. Demo data is synthetic.")

    with st.sidebar:
        st.header("Data")
        uploaded = st.file_uploader("Upload customer journey CSV", type=["csv"])
        source_choice = st.radio(
            "Data source",
            ["Synthetic sample dataset", "Uploaded dataset"],
            index=1 if uploaded is not None else 0,
        )

    selected_upload = uploaded if source_choice == "Uploaded dataset" else None
    result, error = analyze_via_backend(selected_upload)
    if result is None:
        result, fallback_error = fallback_analysis(selected_upload)
        error = fallback_error or error

    if error:
        st.warning(error)
    if result is None:
        st.error("No valid analysis result is available.")
        st.stop()

    validation = result["validation"]
    findings = result["findings"]
    summary = pd.DataFrame(result["summary"])

    if validation["rows_accepted"] == 0:
        st.warning("No valid event rows were found. Check required columns and timestamps.")
        with st.expander("Data quality report"):
            st.json(validation)
        st.stop()

    events = pd.DataFrame(result["events"])
    sessions = int(events["session_id"].nunique())
    customers = int(events["customer_id"].nunique())
    payment_sessions = len({
        item["session_id"] for item in findings
        if item["friction_type"] == "Payment failure"
    })
    cart_sessions = len({
        item["session_id"] for item in findings
        if item["friction_type"] == "Cart abandonment"
    })

    st.info(
        f"Data source: **{result['source']}** · "
        f"{validation['rows_accepted']} valid events · "
        f"{validation['rows_rejected']} rejected rows"
    )
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Customers", customers)
    c2.metric("Sessions", sessions)
    c3.metric("Payment-failure sessions", payment_sessions)
    c4.metric("Cart-abandonment sessions", cart_sessions)

    left, right = st.columns(2)
    with left:
        st.subheader("Customer journey")
        if not summary.empty:
            fig = px.bar(
                summary,
                x="journey_stage",
                y="sessions",
                text="sessions",
                labels={"journey_stage": "Journey stage", "sessions": "Sessions"},
            )
            fig.update_layout(xaxis_title=None, yaxis_title="Distinct sessions")
            st.plotly_chart(fig, use_container_width=True)
    with right:
        st.subheader("Friction overview")
        if findings:
            friction_counts = (
                pd.DataFrame(findings)
                .groupby("friction_type")
                .size()
                .reset_index(name="signals")
            )
            fig = px.pie(
                friction_counts,
                names="friction_type",
                values="signals",
                hole=0.45,
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.success("No supported friction signals found in this dataset.")

    st.subheader("Detected friction and recovery actions")
    if findings:
        view = pd.DataFrame(findings)
        st.dataframe(
            view[
                [
                    "friction_type",
                    "customer_id",
                    "session_id",
                    "journey_stage",
                    "severity",
                    "explanation",
                    "recommended_action",
                ]
            ],
            use_container_width=True,
            hide_index=True,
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

    st.caption(
        "Signals are rule-based, not trained ML predictions. "
        "Cart abandonment is a session-level signal, not proof of the reason."
    )


if __name__ == "__main__":
    main()
