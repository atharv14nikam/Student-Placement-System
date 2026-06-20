import streamlit as st
from pages_custom.api import api_get

def show():
    st.title("📊 Dashboard")
    st.markdown("Welcome back! Here's a quick overview.")
    st.divider()

    data = api_get("/analytics/overview")

    if data:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("👨‍🎓 Total Students", data.get("total_students", 0))
        col2.metric("📝 Total Assessments", data.get("total_assessments", 0))
        col3.metric("🏢 Students Placed", data.get("total_placed", 0))
        col4.metric("⭐ Average CGPA", data.get("average_cgpa", 0))
    else:
        st.warning("Could not load dashboard data. Make sure the API server is running.")

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Placement Summary")
        placement_data = api_get("/analytics/placements/summary")
        if placement_data:
            import pandas as pd
            df = pd.DataFrame(list(placement_data.items()), columns=["Status", "Count"])
            st.bar_chart(df.set_index("Status"))

    with col2:
        st.subheader("🏫 Attendance by College")
        att_data = api_get("/analytics/attendance/college")
        if att_data:
            import pandas as pd
            df = pd.DataFrame([
                {"College": k, "Attendance %": v["percentage"]}
                for k, v in att_data.items()
            ])
            if not df.empty:
                st.bar_chart(df.set_index("College"))
            else:
                st.info("No attendance data yet.")
        else:
            st.info("No attendance data yet.")
