import streamlit as st
from database import init_db
init_db()
from PIL import Image

# Page Config (with icon)
st.set_page_config(
    page_title="AI Fraud Detection",
    page_icon="assets/logo.png",
    layout="wide"
)

# Load logo
logo = Image.open("assets/logo.png")

# Header layout
col1, col2 = st.columns([1, 6])

with col1:
    st.image(logo, width=90)

with col2:
    st.markdown("<h1 style='margin-bottom:0;'>AI Fraud Detection System</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color:gray;'>Secure • Intelligent • Real-Time Monitoring</p>", unsafe_allow_html=True)

st.markdown("---")

# ------------------------
# SESSION STATE INIT
# ------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ------------------------
# LOGIN FUNCTION
# ------------------------
def login():

    st.title("🔐 Fraud Detection System Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        # Simple demo credentials
        if username == "vaibhav" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login Successful ✅")
            st.rerun()
        else:
            st.error("Invalid Credentials ❌")


# ------------------------
# LOGOUT FUNCTION
# ------------------------
def logout():
    st.session_state.logged_in = False
    st.rerun()


# ------------------------
# MAIN APP CONTROL
# ------------------------
if not st.session_state.logged_in:
    login()
else:
    st.sidebar.success("Logged in as Admin")
    if st.sidebar.button("Logout"):
        logout()

    st.title("🏦 AI Fraud Detection Dashboard")
    st.write("Welcome to the professional fraud detection system.")