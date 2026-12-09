
import streamlit as st
import auth

auth.create_auth_tables()

st.set_page_config(
    page_title="TN Government Officer Portal",
    page_icon="🏛️",
    layout="wide"
)

st.title("🏛️ Government Officer Portal")
st.caption("Tamil Nadu Smart Governance | Department Management")

if "officer" not in st.session_state:
    st.session_state.officer = None

# OFFICER LOGIN
if st.session_state.officer is None:

    st.subheader("🔐 Officer Secure Login")

    with st.form("officer_login_form"):

        username = st.text_input("Officer Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login = st.form_submit_button(
            "LOGIN AS OFFICER",
            use_container_width=True
        )

        if login:
            officer = auth.officer_login(
                username,
                password
            )

            if officer:
                st.session_state.officer = officer
                st.success("Officer Login Successful!")
                st.rerun()
            else:
                st.error("Invalid Officer Username or Password.")

else:

    officer_id, officer_name, department = (
        st.session_state.officer
    )

    st.success(f"Welcome Officer {officer_name}")

    st.write(
        f"Officer ID: TN-OFF-{officer_id:05d}"
    )

    st.write(f"Department: {department}")

    st.divider()

    st.subheader("Officer Dashboard")

    st.info(
        "Your department complaint management dashboard "
        "will be connected to the grievance database."
    )

    st.metric("Officer Account", "Active")

    if st.button("LOGOUT"):
        st.session_state.officer = None
        st.rerun()
