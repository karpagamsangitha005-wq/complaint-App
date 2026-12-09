
import streamlit as st
import auth

auth.create_auth_tables()

st.set_page_config(
    page_title="Citizen Portal",
    page_icon="🏛️",
    layout="centered"
)

st.title("🏛️ Tamil Nadu Smart Governance")
st.subheader("Citizen Registration & Login Portal")

if "citizen" not in st.session_state:
    st.session_state.citizen = None

tab1, tab2 = st.tabs([
    "📝 Citizen Registration",
    "🔐 Citizen Login"
])

# CITIZEN REGISTRATION
with tab1:
    st.subheader("Create New Citizen Account")

    with st.form("citizen_registration"):

        name = st.text_input("Full Name")
        mobile = st.text_input(
            "Mobile Number",
            max_chars=10
        )
        email = st.text_input("Email Address")
        password = st.text_input(
            "Create Password",
            type="password"
        )
        confirm = st.text_input(
            "Confirm Password",
            type="password"
        )

        submitted = st.form_submit_button(
            "REGISTER ACCOUNT",
            use_container_width=True
        )

        if submitted:
            if not name or not mobile or not password:
                st.error("Please fill all required fields.")

            elif not mobile.isdigit() or len(mobile) != 10:
                st.error("Enter a valid 10-digit mobile number.")

            elif len(password) < 8:
                st.error("Password must contain at least 8 characters.")

            elif password != confirm:
                st.error("Passwords do not match.")

            else:
                citizen_id = auth.register_citizen(
                    name,
                    mobile,
                    email,
                    password
                )

                if citizen_id:
                    st.success("✓ Account Registered Successfully!")
                    st.info(
                        f"Your Citizen ID: TN-CIT-{citizen_id:05d}"
                    )
                else:
                    st.error("Mobile number already registered.")

# CITIZEN LOGIN
with tab2:
    st.subheader("Citizen Login")

    with st.form("citizen_login_form"):

        login_mobile = st.text_input("Registered Mobile Number")
        login_password = st.text_input(
            "Password",
            type="password"
        )

        login = st.form_submit_button(
            "LOGIN",
            use_container_width=True
        )

        if login:
            citizen = auth.citizen_login(
                login_mobile,
                login_password
            )

            if citizen:
                st.session_state.citizen = citizen
                st.success("Login Successful!")
            else:
                st.error("Invalid Mobile Number or Password.")

# CITIZEN DASHBOARD
if st.session_state.citizen:

    citizen_id, citizen_name = st.session_state.citizen

    st.divider()
    st.success(f"Welcome, {citizen_name}!")

    st.write(
        f"Your Citizen ID: TN-CIT-{citizen_id:05d}"
    )

    st.info("Citizen Portal Login Active")

    if st.button("LOGOUT"):
        st.session_state.citizen = None
        st.rerun()
