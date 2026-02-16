import streamlit as st
from database import create_table, register_user, login_user

st.set_page_config(page_title="Smart Financial Risk System")

create_table()

st.title("🏦 Smart Financial Risk Management System")

menu = st.sidebar.selectbox("Menu", ["Login", "Register"])

if menu == "Register":
    st.subheader("Create Account")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Admin", "User"])

    if st.button("Register"):
        register_user(username, password, role)
        st.success("Account Created Successfully")

elif menu == "Login":
    st.subheader("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = login_user(username, password)
        if user:
            st.session_state["login"] = True
            st.session_state["role"] = user[2]
            st.success("Login Successful! Use sidebar pages.")
        else:
            st.error("Invalid Credentials")
