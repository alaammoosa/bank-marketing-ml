"""Streamlit decision-support app: should the bank call this client?

Run from the project folder:
    streamlit run app/app.py
"""
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "final_model.joblib"


@st.cache_resource
def load_bundle():
    return joblib.load(MODEL_PATH)


def build_client(values):
    """Turn the form values into the one-row table the model expects."""
    client = pd.DataFrame([values])
    client["contacted_before"] = int(values["pdays"] != -1)   # same rule as in data cleaning
    return client


def score_client(bundle, client):
    score = float(bundle["model"].predict_proba(client)[:, 1][0])
    return score, score >= bundle["threshold"]


def main():
    st.set_page_config(page_title="Term-deposit call planner", page_icon="📞")
    st.title("📞 Term-deposit call planner")
    st.write("Decision support for the bank's call-centre team: **should we call this client "
             "in the next term-deposit campaign?**")

    if not MODEL_PATH.exists():
        st.error("Model file not found. Run the notebook first (section 17 saves `models/final_model.joblib`).")
        st.stop()

    bundle = load_bundle()
    cats, ranges = bundle["categories"], bundle["numeric_ranges"]

    def num(label, col, step=1):
        lo, hi, med = ranges[col]
        return st.number_input(label, min_value=int(lo), max_value=int(hi), value=int(med), step=step)

    with st.form("client"):
        st.subheader("Client information")
        c1, c2 = st.columns(2)
        with c1:
            age = num("Age", "age")
            job = st.selectbox("Job", cats["job"])
            marital = st.selectbox("Marital status", cats["marital"])
            education = st.selectbox("Education", cats["education"])
            balance = num("Average yearly balance (€)", "balance", step=100)
        with c2:
            default = st.selectbox("Has credit in default?", cats["default"])
            housing = st.selectbox("Has a housing loan?", cats["housing"])
            loan = st.selectbox("Has a personal loan?", cats["loan"])
            contact = st.selectbox("Contact type", cats["contact"])

        st.subheader("Campaign information")
        c3, c4 = st.columns(2)
        with c3:
            month = st.selectbox("Month of contact", cats["month"])
            day = num("Day of month", "day")
            campaign = num("Contacts in this campaign", "campaign")
        with c4:
            pdays = num("Days since previous campaign contact (-1 = never)", "pdays")
            previous = num("Contacts before this campaign", "previous")
            poutcome = st.selectbox("Outcome of previous campaign", cats["poutcome"])

        submitted = st.form_submit_button("Get recommendation")

    if submitted:
        client = build_client({
            "age": age, "job": job, "marital": marital, "education": education, "default": default,
            "balance": balance, "housing": housing, "loan": loan, "contact": contact, "day": day,
            "month": month, "campaign": campaign, "pdays": pdays, "previous": previous, "poutcome": poutcome,
        })
        score, call = score_client(bundle, client)

        st.subheader("Recommendation")
        if call:
            st.success("✅ **Call this client** — the score is above the decision threshold.")
        else:
            st.info("⏭️ **Lower priority** — the score is below the decision threshold.")

        m1, m2 = st.columns(2)
        m1.metric("Model score (0–1)", f"{score:.2f}")
        m2.metric("Decision threshold", f"{bundle['threshold']:.2f}")
        st.progress(min(score, 1.0))

    with st.expander("ℹ️ How to read this / limitations", expanded=False):
        t = bundle["test_results"]
        st.markdown(f"""
- **The score is a ranking score, not a reliable probability.** Random Forest scores are not calibrated:
  a score of 0.40 does not mean a 40% chance of subscribing. Higher score = more likely than lower score.
- The threshold ({bundle['threshold']:.2f}) was chosen on validation data assuming that missing a subscriber
  costs **5×** a wasted call. A different business cost would change it.
- Test-set performance: recall {t['recall']:.2f}, precision {t['precision']:.2f}, ROC-AUC {t['roc_auc']:.2f}
  → the model still misses part of the subscribers and many calls will still end with "no".
- Trained on one Portuguese bank's campaigns (2008–2010); results may not transfer to other banks or periods.
- Call duration is **not** used on purpose: it is only known after the call (data leakage).
""")


if __name__ == "__main__":
    main()
