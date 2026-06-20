import streamlit as st
from pages_custom.api import api_post, api_post_form, api_get

SECURITY_QUESTIONS = [
    "What is your mother's maiden name?",
    "What was the name of your first pet?",
    "What city were you born in?",
    "What is your favourite teacher's name?",
    "What was your childhood nickname?",
]

def show():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<h1 style='text-align:center'>🎓 Placement Portal</h1>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; color:gray'>Student Placement Management System</p>", unsafe_allow_html=True)
        st.divider()

        tab1, tab2, tab3 = st.tabs(["Login", "Register", "Forgot Password"])

        # ── Login ──────────────────────────────────────────────
        with tab1:
            with st.form("login_form"):
                st.subheader("Login")
                email = st.text_input("Email")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Login", use_container_width=True)

                if submitted:
                    if not email or not password:
                        st.error("Please fill all fields")
                    else:
                        result, ok = api_post_form("/auth/login", {"username": email, "password": password})
                        if ok and result:
                            st.session_state.token = result["access_token"]
                            user = api_get("/auth/me")
                            if user:
                                st.session_state.user = user
                                st.success("Logged in!")
                                st.rerun()
                        else:
                            st.error("Invalid email or password")

        # ── Register ───────────────────────────────────────────
        with tab2:
            with st.form("register_form"):
                st.subheader("Register")
                full_name = st.text_input("Full Name")
                email_r = st.text_input("Email", key="reg_email")
                password_r = st.text_input("Password", type="password", key="reg_pass")
                role = st.selectbox("Role", ["student", "trainer", "admin"])
                college = st.text_input("College Name")
                st.divider()
                st.markdown("**Security Question** (for password recovery)")
                security_question = st.selectbox("Choose a question", SECURITY_QUESTIONS)
                security_answer = st.text_input("Your Answer", key="sec_ans")
                submitted_r = st.form_submit_button("Register", use_container_width=True)

                if submitted_r:
                    if not full_name or not email_r or not password_r or not security_answer:
                        st.error("Please fill all fields including security answer")
                    else:
                        result, ok = api_post("/auth/register", {
                            "full_name": full_name,
                            "email": email_r,
                            "password": password_r,
                            "role": role,
                            "college": college,
                            "security_question": security_question,
                            "security_answer": security_answer
                        })
                        if ok:
                            st.success("Registered! Please login.")
                        else:
                            if result is None:
                                st.error("Backend not responding.")
                            else:
                                st.error(result.get("detail", "Registration failed"))

        # ── Forgot Password ────────────────────────────────────
        with tab3:
            st.subheader("Forgot Password")

            step = st.session_state.get("fp_step", 1)

            if step == 1:
                with st.form("fp_step1"):
                    fp_email = st.text_input("Enter your registered Email")
                    if st.form_submit_button("Get Security Question", use_container_width=True):
                        if not fp_email:
                            st.error("Please enter your email")
                        else:
                            result, ok = api_post("/auth/forgot-password/get-question", {"email": fp_email})
                            if ok and result:
                                st.session_state.fp_email = fp_email
                                st.session_state.fp_question = result.get("security_question")
                                st.session_state.fp_step = 2
                                st.rerun()
                            else:
                                if result:
                                    st.error(result.get("detail", "Email not found"))
                                else:
                                    st.error("Email not found")

            elif step == 2:
                st.info(f"**Security Question:** {st.session_state.get('fp_question')}")
                with st.form("fp_step2"):
                    answer = st.text_input("Your Answer")
                    new_password = st.text_input("New Password", type="password")
                    confirm_password = st.text_input("Confirm New Password", type="password")

                    c1, c2 = st.columns(2)
                    if c1.form_submit_button("Reset Password", use_container_width=True):
                        if not answer or not new_password or not confirm_password:
                            st.error("Please fill all fields")
                        elif new_password != confirm_password:
                            st.error("Passwords do not match")
                        else:
                            result, ok = api_post("/auth/forgot-password/reset", {
                                "email": st.session_state.fp_email,
                                "security_answer": answer,
                                "new_password": new_password
                            })
                            if ok:
                                st.success("Password reset! Please login with your new password.")
                                st.session_state.fp_step = 1
                            else:
                                if result:
                                    st.error(result.get("detail", "Reset failed"))
                                else:
                                    st.error("Reset failed")

                    if c2.form_submit_button("Back", use_container_width=True):
                        st.session_state.fp_step = 1
                        st.rerun()
