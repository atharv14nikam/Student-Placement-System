import streamlit as st
import pandas as pd
from pages_custom.api import api_get, api_post, api_delete
from datetime import date

def show():
    st.title("📝 Assessments")
    tab1, tab2 = st.tabs(["View Assessments", "Add Assessment"])

    with tab1:
        student_id = st.number_input("Enter Student ID", min_value=1, step=1)
        if st.button("Load Assessments", use_container_width=True):
            records = api_get(f"/assessments/student/{student_id}")
            perf = api_get(f"/analytics/performance/student/{student_id}")

            if perf:
                st.metric("Average Score", f"{perf['average_score_percentage']}%")

            if records:
                df = pd.DataFrame(records)
                df["score_%"] = (df["score"] / df["max_score"] * 100).round(2)
                st.dataframe(df[["id", "title", "subject", "score", "max_score", "score_%", "date", "feedback"]], use_container_width=True)

                st.subheader("Score Trend")
                st.line_chart(df.set_index("title")["score_%"])
            else:
                st.info("No assessments found for this student.")

        st.divider()
        del_id = st.number_input("Assessment ID to delete", min_value=1, step=1)
        if st.button("🗑️ Delete Assessment"):
            ok = api_delete(f"/assessments/{del_id}")
            st.success("Deleted!") if ok else st.error("Delete failed")

    with tab2:
        st.subheader("Add New Assessment")
        with st.form("add_assessment"):
            col1, col2 = st.columns(2)
            student_id_a = col1.number_input("Student ID", min_value=1, step=1, key="ass_sid")
            title = col2.text_input("Assessment Title")
            subject = col1.text_input("Subject")
            score = col2.number_input("Score Obtained", min_value=0.0, step=0.5)
            max_score = col1.number_input("Max Score", min_value=1.0, step=0.5, value=100.0)
            ass_date = col2.date_input("Date", value=date.today())
            feedback = st.text_area("Feedback (optional)")

            if st.form_submit_button("Add Assessment", use_container_width=True):
                result, ok = api_post("/assessments/", {
                    "student_id": int(student_id_a),
                    "title": title,
                    "subject": subject,
                    "score": score,
                    "max_score": max_score,
                    "date": str(ass_date),
                    "feedback": feedback or None
                })
                if ok:
                    st.success(f"Assessment '{title}' added!")
                else:
                    st.error(result.get("detail", "Failed to add assessment"))
