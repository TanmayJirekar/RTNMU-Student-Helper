import streamlit as st
import database as db

def init_auth():
    if "user" not in st.session_state:
        st.session_state.user = None
    if "role" not in st.session_state:
        st.session_state.role = None

def login():
    st.sidebar.subheader("Login / Register")
    
    with st.sidebar.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        col1, col2 = st.columns(2)
        submit_login = col1.form_submit_button("Login")
        submit_register = col2.form_submit_button("Register")
        
    if submit_login:
        role = db.verify_user(username, password)
        if role:
            st.session_state.user = username
            st.session_state.role = role
            st.sidebar.success(f"Logged in as {username}")
            st.rerun()
        else:
            st.sidebar.error("Invalid credentials!")
            
    if submit_register:
        if not username or not password:
            st.sidebar.error("Please enter both username and password")
        elif db.add_user(username, password):
            st.sidebar.success("Registered successfully! You can now log in.")
        else:
            st.sidebar.error("Username already exists.")

def logout():
    st.session_state.user = None
    st.session_state.role = None
    st.rerun()

def auth_widget():
    init_auth()
    if st.session_state.user is None:
        login()
    else:
        st.sidebar.write(f"👤 Welcome, **{st.session_state.user}** ({st.session_state.role})")
        if st.sidebar.button("Logout"):
            logout()

def is_admin():
    return st.session_state.get("role") == "admin"

def is_logged_in():
    return st.session_state.get("user") is not None
