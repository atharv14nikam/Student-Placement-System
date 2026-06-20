import streamlit as st

st.set_page_config(
    page_title="Student Placement Management System",
    page_icon="🎓",
    layout="wide"
)

# ── Session state defaults ──────────────────────────────────────────────────
if "token" not in st.session_state:
    st.session_state.token = None
if "user" not in st.session_state:
    st.session_state.user = None

# ── Route to correct page ───────────────────────────────────────────────────
if st.session_state.token is None:
    from pages_custom import login
    login.show()
else:
    role = st.session_state.user.get("role", "student")

    with st.sidebar:
        st.image("https://img.icons8.com/color/96/graduation-cap.png", width=60)
        st.markdown(f"### 👤 {st.session_state.user['full_name']}")
        st.markdown(f"**Role:** `{role.capitalize()}`")
        st.markdown(f"**College:** {st.session_state.user.get('college') or 'N/A'}")
        st.divider()

        if role == "admin":
            pages = ["Dashboard", "Students", "Attendance", "Assessments", "Placements", "Analytics"]
        elif role == "trainer":
            pages = ["Dashboard", "Students", "Attendance", "Assessments", "Placements", "Analytics"]
        else:
            pages = ["My Profile", "My Attendance", "My Assessments", "My Placements"]

        page = st.radio("Navigate", pages, label_visibility="collapsed")
        st.divider()

        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.token = None
            st.session_state.user = None
            st.rerun()

    from pages_custom import dashboard, students, attendance, assessments, placements, analytics, student_view

    if page == "Dashboard":
        dashboard.show()
    elif page == "Students":
        students.show()
    elif page == "Attendance":
        attendance.show()
    elif page == "Assessments":
        assessments.show()
    elif page == "Placements":
        placements.show()
    elif page == "Analytics":
        analytics.show()
    elif page == "My Profile":
        student_view.show_profile()
    elif page == "My Attendance":
        student_view.show_attendance()
    elif page == "My Assessments":
        student_view.show_assessments()
    elif page == "My Placements":
        student_view.show_placements()
