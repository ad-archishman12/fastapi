import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(page_title="FastAPI + Streamlit Auth", page_icon="🔐")

st.title("FastAPI + Streamlit Authentication")

# ---------------- SESSION INIT ----------------
if "token" not in st.session_state:
    st.session_state.token = None

# ---------------- LOGIN UI ----------------
if st.session_state.token is None:
    st.subheader("Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        with st.spinner("Authenticating..."):
            response = requests.post(
                f"{API_URL}/login",
                data={
                    "username": username,
                    "password": password
                }
            )

        if response.status_code == 200:
            st.session_state.token = response.json()["access_token"]
            st.success("Login successful 🎉")
            st.rerun()
        else:
            st.error("Invalid username or password")

# ---------------- AUTHENTICATED UI ----------------
else:
    st.success("You are logged in")

    headers = {
        "Authorization": f"Bearer {st.session_state.token}"
    }

    if st.button("Access Protected API"):
        response = requests.get(
            f"{API_URL}/protected",
            headers=headers
        )

        if response.status_code == 200:
            st.json(response.json())
        elif response.status_code == 401:
            st.error("Session expired. Please login again.")
            st.session_state.token = None
            st.rerun()
        else:
            st.error("Something went wrong")

    # ---------------- LOGOUT ----------------
    if st.button("Logout"):
        st.session_state.token = None
        st.success("Logged out successfully")
        st.rerun()
