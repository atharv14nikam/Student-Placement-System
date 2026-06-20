import streamlit as st
import pandas as pd
from pages_custom.api import api_get, api_post, api_put
from datetime import date

def show():
    st.title("🏢 Placement Drives")
    tab1, tab2, tab3 = st.tabs(["All Drives", "Applications", "Add Drive"])

    with tab1:
        drives = api_get("/placements/drives")
        if drives:
            df = pd.DataFrame(drives)
            st.dataframe(df, use_container_width=True)

            st.divider()
            st.subheader("Apply Student to Drive")
            with st.form("apply_drive"):
                col1, col2 = st.columns(2)
                student_id = col1.number_input("Student ID", min_value=1, step=1)
                drive_id = col2.number_input("Drive ID", min_value=1, step=1)
                if st.form_submit_button("Apply", use_container_width=True):
                    result, ok = api_post("/placements/apply", {
                        "student_id": int(student_id),
                        "drive_id": int(drive_id)
                    })
                    if ok:
                        st.success("Application submitted!")
                    else:
                        st.error(result.get("detail", "Failed"))
        else:
            st.info("No placement drives found.")

    with tab2:
        st.subheader("View & Update Applications")
        col1, col2 = st.columns(2)

        drive_id_v = col1.number_input("Drive ID", min_value=1, step=1, key="drv_view")
        if col1.button("Load Applications"):
            apps = api_get(f"/placements/applications/drive/{drive_id_v}")
            if apps:
                df = pd.DataFrame(apps)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("No applications for this drive.")

        st.divider()
        st.subheader("Update Application Status")
        with st.form("update_app"):
            app_id = st.number_input("Application ID", min_value=1, step=1)
            status = st.selectbox("Status", ["applied", "shortlisted", "interviewed", "selected", "rejected"])
            feedback = st.text_area("Interview Feedback")
            offer = st.text_input("Offer Letter (URL/path)")

            if st.form_submit_button("Update Status", use_container_width=True):
                payload = {"status": status}
                if feedback: payload["interview_feedback"] = feedback
                if offer: payload["offer_letter"] = offer
                result, ok = api_put(f"/placements/applications/{app_id}", payload)
                if ok:
                    st.success(f"Status updated to '{status}'")
                else:
                    st.error(result.get("detail", "Update failed"))

    with tab3:
        st.subheader("Create New Placement Drive")
        with st.form("add_drive"):
            col1, col2 = st.columns(2)
            company = col1.text_input("Company Name")
            role = col2.text_input("Job Role")
            package = col1.number_input("Package (LPA)", min_value=0.0, step=0.5)
            drive_date = col2.date_input("Drive Date", value=date.today())
            min_cgpa = col1.number_input("Min CGPA Required", min_value=0.0, max_value=10.0, step=0.1)
            description = st.text_area("Description")

            if st.form_submit_button("Create Drive", use_container_width=True):
                result, ok = api_post("/placements/drives", {
                    "company_name": company,
                    "role": role,
                    "package": package,
                    "drive_date": str(drive_date),
                    "eligibility_cgpa": min_cgpa,
                    "description": description
                })
                if ok:
                    st.success(f"Drive for '{company}' created!")
                else:
                    st.error(result.get("detail", "Failed to create drive"))
