
import streamlit as st
import pandas as pd
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

st.set_page_config(page_title="College Notice System", page_icon="📢", layout="centered")
st.title("📢 College Notice Distribution via Email/SMS")

menu = ["🏠 Home", "📝 Send Notice", "📋 View Sent Notices"]
choice = st.sidebar.selectbox("Menu", menu)

if "notices" not in st.session_state:
    st.session_state["notices"] = pd.DataFrame(columns=["Subject", "Message", "Recipients", "Status"])

def send_email(subject, message, recipient_email):
    try:
        sender_email = "your_email@gmail.com"
        sender_password = "your_app_password"
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = recipient_email
        msg["Subject"] = subject
        msg.attach(MIMEText(message, "plain"))

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(msg)
        return "✅ Sent"
    except Exception as e:
        return f"❌ Failed: {str(e)}"

if choice == "🏠 Home":
    st.subheader("Welcome to College Notice Automation System")
    st.info("Use the sidebar to send new notices or view sent history.")

elif choice == "📝 Send Notice":
    st.subheader("Send New Notice")
    with st.form("notice_form"):
        subject = st.text_input("Notice Subject")
        message = st.text_area("Notice Message")
        recipients = st.text_area("Recipient Email IDs (comma-separated)")
        submit = st.form_submit_button("Send Notice")

        if submit:
            recipients_list = [r.strip() for r in recipients.split(",") if r.strip()]
            status = [send_email(subject, message, r) for r in recipients_list]

            data = pd.DataFrame([[subject, message, ", ".join(recipients_list), ", ".join(status)]],
                                columns=["Subject", "Message", "Recipients", "Status"])
            st.session_state["notices"] = pd.concat([st.session_state["notices"], data], ignore_index=True)
            st.success("✅ Notice sent successfully!")

elif choice == "📋 View Sent Notices":
    st.subheader("All Sent Notices")
    st.dataframe(st.session_state["notices"])
