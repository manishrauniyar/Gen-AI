from dotenv import load_dotenv
import streamlit as st
import json
import re

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0
)

st.set_page_config(
    page_title="Hospital Email Router AI",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #0f766e;
}
.card {
    padding: 20px;
    border-radius: 15px;
    background-color: #f8fafc;
    border: 1px solid #e2e8f0;
}
.result-box {
    padding: 18px;
    border-radius: 12px;
    background-color: #ecfeff;
    border-left: 6px solid #0891b2;
}
.danger {
    padding: 18px;
    border-radius: 12px;
    background-color: #fee2e2;
    border-left: 6px solid #dc2626;
}
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='main-title'>🏥 Hospital Email Routing AI</div>", unsafe_allow_html=True)
st.write("AI reads hospital emails, understands the intent, categorizes them, and routes them to the correct department.")

st.divider()

system_prompt = """
You are a hospital email routing AI.

Your task:
1. Read the user's hospital email.
2. Identify the intent.
3. Categorize the email.
4. Decide the correct hospital department.
5. Decide priority level.

Categories allowed:
- Appointment
- Billing
- Lab Report
- Emergency
- General Query

Departments allowed:
- Appointment Desk
- Billing Department
- Lab Reports Department
- Emergency Department
- General Help Desk

Priority allowed:
- Low
- Medium
- High
- Critical

Return only valid JSON in this format:

{
  "intent": "",
  "category": "",
  "department": "",
  "priority": "",
  "reason": "",
  "suggested_action": ""
}
"""

def clean_json(text):
    text = text.strip()
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)
    return text.strip()

def route_email(email_text):
    response = gemini.invoke([
        SystemMessage(content=system_prompt),
        HumanMessage(content=email_text)
    ])

    cleaned = clean_json(response.content)

    try:
        return json.loads(cleaned)
    except:
        return {
            "intent": "Unable to parse",
            "category": "General Query",
            "department": "General Help Desk",
            "priority": "Medium",
            "reason": response.content,
            "suggested_action": "Human review required"
        }

col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("📩 Incoming Email")

    sample = st.selectbox(
        "Try sample email",
        [
            "Select sample",
            "I want to book an appointment with a cardiologist.",
            "I have not received my bill.",
            "My test reports are missing.",
            "This is an emergency. My father is having chest pain.",
            "What are your hospital visiting hours?"
        ]
    )

    default_text = "" if sample == "Select sample" else sample

    email_text = st.text_area(
        "Paste patient email here",
        value=default_text,
        height=220,
        placeholder="Example: I want to book an appointment with a cardiologist."
    )

    analyze_btn = st.button("🚀 Analyze & Route Email", use_container_width=True)

with col2:
    st.subheader("⚙️ Routing Departments")

    st.markdown("""
    <div class='card'>
    <b>Appointment</b> → Appointment Desk<br><br>
    <b>Billing</b> → Billing Department<br><br>
    <b>Lab Report</b> → Lab Reports Department<br><br>
    <b>Emergency</b> → Emergency Department<br><br>
    <b>General Query</b> → General Help Desk
    </div>
    """, unsafe_allow_html=True)

if analyze_btn:
    if not email_text.strip():
        st.warning("Please enter an email first.")
    else:
        with st.spinner("AI is reading and routing the email..."):
            result = route_email(email_text)

        st.divider()
        st.subheader("✅ AI Routing Result")

        priority = result.get("priority", "")

        if priority == "Critical":
            box_class = "danger"
        else:
            box_class = "result-box"

        st.markdown(f"""
        <div class='{box_class}'>
        <h3>Department: {result.get("department", "N/A")}</h3>
        <p><b>Intent:</b> {result.get("intent", "N/A")}</p>
        <p><b>Category:</b> {result.get("category", "N/A")}</p>
        <p><b>Priority:</b> {result.get("priority", "N/A")}</p>
        <p><b>Reason:</b> {result.get("reason", "N/A")}</p>
        <p><b>Suggested Action:</b> {result.get("suggested_action", "N/A")}</p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        st.subheader("📌 Final Route")

        department = result.get("department", "General Help Desk")

        if department == "Appointment Desk":
            st.success("Email routed to Appointment Desk.")
        elif department == "Billing Department":
            st.info("Email routed to Billing Department.")
        elif department == "Lab Reports Department":
            st.warning("Email routed to Lab Reports Department.")
        elif department == "Emergency Department":
            st.error("Critical email routed to Emergency Department immediately.")
        else:
            st.info("Email routed to General Help Desk.")