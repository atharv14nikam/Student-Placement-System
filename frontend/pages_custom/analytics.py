import streamlit as st
import pandas as pd
from pages_custom.api import api_get

def show():
    st.title("📊 Analytics & Reports")

    tab1, tab2, tab3 = st.tabs(["Overview", "Attendance Report", "Student Performance"])

    with tab1:
        st.subheader("System Overview")
        data = api_get("/analytics/overview")
        if data:
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Total Students", data["total_students"])
            col2.metric("Total Assessments", data["total_assessments"])
            col3.metric("Students Placed", data["total_placed"])
            col4.metric("Average CGPA", data["average_cgpa"])

        st.divider()
        st.subheader("Placement Status Breakdown")
        placement = api_get("/analytics/placements/summary")
        if placement:
            df = pd.DataFrame(list(placement.items()), columns=["Status", "Count"])
            col1, col2 = st.columns(2)
            col1.bar_chart(df.set_index("Status"))
            col2.dataframe(df, use_container_width=True)

    with tab2:
        st.subheader("Attendance by College")
        att = api_get("/analytics/attendance/college")
        if att:
            df = pd.DataFrame([
                {"College": k, "Attendance %": v["percentage"]}
                for k, v in att.items()
            ])
            if not df.empty:
                st.bar_chart(df.set_index("College"))
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No attendance records yet.")
        else:
            st.info("No data available.")

    with tab3:
        st.subheader("Student Performance Report")
        student_id = st.number_input("Enter Student ID", min_value=1, step=1)
        if st.button("Generate Report", use_container_width=True):
            perf = api_get(f"/analytics/performance/student/{student_id}")
            if perf:
                st.metric("Average Score", f"{perf['average_score_percentage']}%")
                if perf["assessments"]:
                    df = pd.DataFrame(perf["assessments"])
                    st.line_chart(df.set_index("title")["percentage"])
                    st.dataframe(df, use_container_width=True)
                else:
                    st.info("No assessments found for this student.")
