import streamlit as st
import requests

N8N_BASE_URL = "https://shikhar-mah.app.n8n.cloud/webhook/knowlegde"

def render():
    st.header("Feedback, Learning & Knowledge Base Update")

    st.subheader("Submit Ticket Feedback")

    with st.form("feedback_form"):
        ticket_id = st.text_input("Ticket ID")
        feedback_rating = st.slider("Rating", 1, 5)
        feedback_comment = st.text_area("Feedback Comment")

        submit = st.form_submit_button("Submit Request")

    if submit:

        if not ticket_id or not feedback_rating or not feedback_comment:
            st.error("Please fill all required fields.")
            return

        payload = {
            "ticket_id": ticket_id,
            "feedback_rating": feedback_rating,
            "feedback_comment": feedback_comment
        }



        try:
            res = requests.post(N8N_BASE_URL, json=payload)

            if res.status_code != 200:
                st.error("Request failed (backend error).")
                st.write(res.text)
                return

            data = res.json()

            # ✅ SUCCESS
            if data.get("Status") == "Success":
                st.success("✅ Feedback Submitted Successfully!")


            # ❌ FAILURE RESPONSE FROM BACKEND
            elif data.get("Status") == "Rejected":
                st.error("❌ Feedback Submission Failed")

            # ⚠️ Unexpected response
            else:
                st.warning("Unexpected response from backend.")
                st.json(data)

        except Exception as e:
            st.error("Ticket Id not found.")
            # st.write(str(e))

