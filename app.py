import streamlit as st
import flow1_inventory_flow as inventory_flow
import flow2_diagnosis_flow as diagnosis_flow
import flow5_lifecycle_flow as lifecycle_flow
import flow6_feedback_flow as feedback_flow

st.set_page_config(page_title="AI IT Support Helper", layout="wide")

st.title("AI IT Support Helper")

menu = st.sidebar.selectbox(
    "Select Flow",
    [
        "Laptop Inventory & Availability Flow",
        "Issue Diagnosis Using Text & Images Flow",
        "Asset Lifecycle & Replacement Recommendation Flow",
        "Feedback, Learning & Knowledge Base Update Flow"
    ]
)

if menu == "Laptop Inventory & Availability Flow":
    inventory_flow.render()

elif menu == "Issue Diagnosis Using Text & Images Flow":
    diagnosis_flow.render()

elif menu == "Asset Lifecycle & Replacement Recommendation Flow":
    lifecycle_flow.render()

elif menu == "Feedback, Learning & Knowledge Base Update Flow":
    feedback_flow.render()
