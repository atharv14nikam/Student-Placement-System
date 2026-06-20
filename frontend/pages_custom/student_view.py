import streamlit as st
import pandas as pd
from pages_custom.api import api_get, api_post

def show_profile():
    st.title("👤 My Profile")
    user = st.session_state.user
    col1, col2 = st.columns(2)
    col1.markdown(f"**Name:** {user['full_name']}")
    col1.markdown(f"**Email:** {user['email']}")
    col2.markdown(f"**Role:** {user['role'].capitalize()}")
    col2.markdown(f"**College:** {user.get('college') or 'N/A'}")
    st.divider()
    st.info("Contact your trainer or admin to update your profile details.")

def show_attendance():
    st.title("📅 My Attendance")
    user = st.session_state.user
    student_id = st.number_input("Your Student ID", min_value=1, step=1,
                                  help="Ask your trainer for your Student ID")
    if st.button("View My Attendance"):
        summary = api_get(f"/attendance/student/{student_id}/summary")
        records = api_get(f"/attendance/student/{student_id}")

        if summary:
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Sessions", summary["total_sessions"])
            col2.metric("Present", summary["present"])
            col3.metric("Absent", summary["absent"])
            col4.metric("Attendance %", f"{summary['percentage']}%")

            if summary["percentage"] < 75:
                st.warning("⚠️ Your attendance is below 75%. Please attend more sessions.")
            else:
                st.success("✅ Good attendance!")

        if records:
            df = pd.DataFrame(records)
            df["is_present"] = df["is_present"].map({True: "✅ Present", False: "❌ Absent"})
            st.dataframe(df[["date", "session", "is_present"]], use_container_width=True)

def show_assessments():
    st.title("📝 My Assessments")
    student_id = st.number_input("Your Student ID", min_value=1, step=1)
    if st.button("View My Assessments"):
        records = api_get(f"/assessments/student/{student_id}")
        perf = api_get(f"/analytics/performance/student/{student_id}")

        if perf:
            st.metric("My Average Score", f"{perf['average_score_percentage']}%")

        if records:
            df = pd.DataFrame(records)
            df["score_%"] = (df["score"] / df["max_score"] * 100).round(2)
            st.dataframe(df[["title", "subject", "score", "max_score", "score_%", "date", "feedback"]], use_container_width=True)
            st.line_chart(df.set_index("title")["score_%"])
        else:
            st.info("No assessments yet.")

def show_placements():
    st.title("🏢 My Placements")

    tab1, tab2 = st.tabs(["Available Drives", "My Applications"])

    with tab1:
        drives = api_get("/placements/drives")
        if drives:
            df = pd.DataFrame(drives)
            st.dataframe(df[["id", "company_name", "role", "package", "drive_date", "eligibility_cgpa"]], use_container_width=True)

            st.divider()
            st.subheader("Apply to a Drive")
            with st.form("student_apply"):
                col1, col2 = st.columns(2)
                student_id = col1.number_input("Your Student ID", min_value=1, step=1)
                drive_id = col2.number_input("Drive ID", min_value=1, step=1)
                if st.form_submit_button("Apply Now", use_container_width=True):
                    result, ok = api_post("/placements/apply", {
                        "student_id": int(student_id),
                        "drive_id": int(drive_id)
                    })
                    if ok:
                        st.success("Applied successfully!")
                    else:
                        st.error(result.get("detail", "Already applied or error occurred"))
        else:
            st.info("No drives available right now.")

    with tab2:
        student_id_v = st.number_input("Your Student ID", min_value=1, step=1, key="my_apps")
        if st.button("View My Applications"):
            apps = api_get(f"/placements/applications/student/{student_id_v}")
            if apps:
                df = pd.DataFrame(apps)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No applications found.")
