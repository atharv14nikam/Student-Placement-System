import streamlit as st
import pandas as pd
from pages_custom.api import api_get, api_post, api_put, api_delete

def show():
    st.title("👨‍🎓 Student Management")
    tab1, tab2 = st.tabs(["View Students", "Add Student"])

    with tab1:
        col1, col2 = st.columns(2)
        college_filter = col1.text_input("Filter by College")
        dept_filter = col2.text_input("Filter by Department")

        params = ""
        if college_filter:
            params += f"?college={college_filter}"
        if dept_filter:
            params += ("&" if params else "?") + f"department={dept_filter}"

        students = api_get(f"/students/{params}")

        if students:
            df = pd.DataFrame(students)
            st.dataframe(df, use_container_width=True)

            st.divider()
            st.subheader("Edit / Delete Student")
            student_id = st.number_input("Enter Student ID to edit", min_value=1, step=1)

            with st.form("edit_student"):
                col1, col2 = st.columns(2)
                dept = col1.text_input("Department")
                year = col2.number_input("Year", min_value=1, max_value=4, step=1)
                cgpa = col1.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.1)
                phone = col2.text_input("Phone")

                c1, c2 = st.columns(2)
                if c1.form_submit_button("Update", use_container_width=True):
                    payload = {}
                    if dept: payload["department"] = dept
                    if year: payload["year"] = year
                    if cgpa: payload["cgpa"] = cgpa
                    if phone: payload["phone"] = phone
                    result, ok = api_put(f"/students/{student_id}", payload)
                    if ok:
                        st.success("Student updated!")
                        st.rerun()
                    else:
                        st.error("Update failed")

                if c2.form_submit_button("🗑️ Delete", use_container_width=True):
                    ok = api_delete(f"/students/{student_id}")
                    if ok:
                        st.success("Student deleted!")
                        st.rerun()
                    else:
                        st.error("Delete failed")
        else:
            st.info("No students found.")

    with tab2:
        st.subheader("Add New Student")
        with st.form("add_student"):
            col1, col2 = st.columns(2)
            user_id = col1.number_input("User ID", min_value=1, step=1)
            roll_number = col2.text_input("Roll Number")
            department = col1.text_input("Department")
            college = col2.text_input("College")
            year = col1.number_input("Year", min_value=1, max_value=4, step=1)
            cgpa = col2.number_input("CGPA", min_value=0.0, max_value=10.0, step=0.1)
            phone = col1.text_input("Phone")
            dob = col2.date_input("Date of Birth")

            if st.form_submit_button("Add Student", use_container_width=True):
                result, ok = api_post("/students/", {
                    "user_id": user_id,
                    "roll_number": roll_number,
                    "department": department,
                    "college": college,
                    "year": int(year),
                    "cgpa": cgpa,
                    "phone": phone,
                    "dob": str(dob)
                })
                if ok:
                    st.success(f"Student {roll_number} added!")
                else:
                    st.error(result.get("detail", "Failed to add student"))
