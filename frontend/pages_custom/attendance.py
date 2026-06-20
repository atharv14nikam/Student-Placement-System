import streamlit as st
import pandas as pd
from pages_custom.api import api_get, api_post, api_delete
from datetime import date

def show():
    st.title("📅 Attendance Management")
    tab1, tab2 = st.tabs(["View Attendance", "Mark Attendance"])

    with tab1:
        student_id = st.number_input("Enter Student ID", min_value=1, step=1, key="view_att")

        col1, col2 = st.columns(2)
        if col1.button("Load Attendance", use_container_width=True):
            records = api_get(f"/attendance/student/{student_id}")
            summary = api_get(f"/attendance/student/{student_id}/summary")

            if summary:
                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Total Sessions", summary["total_sessions"])
                c2.metric("Present", summary["present"])
                c3.metric("Absent", summary["absent"])
                c4.metric("Percentage", f"{summary['percentage']}%")

            if records:
                df = pd.DataFrame(records)
                df["is_present"] = df["is_present"].map({True: "✅ Present", False: "❌ Absent"})
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No attendance records found for this student.")

        if col2.button("Delete a Record", use_container_width=True):
            record_id = st.number_input("Record ID to delete", min_value=1, step=1)
            if st.button("Confirm Delete"):
                ok = api_delete(f"/attendance/{record_id}")
                st.success("Deleted!") if ok else st.error("Failed")

    with tab2:
        st.subheader("Mark Attendance")
        with st.form("mark_attendance"):
            col1, col2 = st.columns(2)
            student_id_m = col1.number_input("Student ID", min_value=1, step=1, key="mark_att")
            session = col2.selectbox("Session", ["Morning", "Afternoon", "Full Day"])
            att_date = col1.date_input("Date", value=date.today())
            is_present = col2.selectbox("Status", ["Present", "Absent"]) == "Present"

            if st.form_submit_button("Mark Attendance", use_container_width=True):
                result, ok = api_post("/attendance/", {
                    "student_id": int(student_id_m),
                    "date": str(att_date),
                    "session": session,
                    "is_present": is_present
                })
                if ok:
                    st.success(f"Attendance marked — {'Present ✅' if is_present else 'Absent ❌'}")
                else:
                    st.error(result.get("detail", "Failed to mark attendance"))
