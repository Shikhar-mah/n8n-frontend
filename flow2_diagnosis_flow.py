import streamlit as st
import requests
import json

N8N_WEBHOOK_URL = "https://viditlimje.app.n8n.cloud/webhook/issue-diagnosis"

def render():
    st.header(":hammer_and_wrench: Issue Diagnosis")

    with st.form("issue_form"):
        full_name = st.text_input("Full Name")
        email = st.text_input("Email")
        issue_description = st.text_area("Issue Description")

        submit = st.form_submit_button("Submit Issue")

    if submit:

        if not full_name or not email or not issue_description:
            st.error("Please fill all required fields.")
            return

        payload = {
            "full_name": full_name,
            "email": email,
            "issue_description": issue_description
        }

        try:
            with st.spinner("Analyzing issue..."):
                res = requests.post(N8N_WEBHOOK_URL, data=payload, timeout=60)

            if res.status_code != 200:
                st.error("Request failed (backend error).")
                st.write(res.text)
                return

            raw = res.json()
            url = ""
            ai_steps = requests.get(url)

            if ai_steps.status_code == 200:
                st.write(ai_steps.text)
            # :white_check_mark: Parse nested JSON
            parsed_output = raw

            # category = parsed_output.get("category", "N/A")
            # causes = parsed_output.get("probable_causes", [])
            steps_text = parsed_output.get("troubleshooting_steps", "")
            # escalation = parsed_output.get("escalation_needed", False)

            steps_list = [s.strip() for s in steps_text.split("\n") if s.strip()]

            # =============================
            # CATEGORY
            # =============================
            st.success(":white_check_mark: Diagnosis Complete")

            st.markdown(f"**Category:** {category}")

            # =============================
            # PROBABLE CAUSES
            # =============================
            st.subheader(":warning: Probable Causes")

            if causes:
                for cause in causes:
                    st.markdown(f"- {cause}")
            else:
                st.write("No probable causes identified.")

            # =============================
            # TROUBLESHOOTING STEPS
            # =============================
            st.subheader(":toolbox: Recommended Steps")

            if steps_list:
                for i, step in enumerate(steps_list, 1):
                    st.markdown(f"**Step {i}:** {step}")
            else:
                st.write("No troubleshooting steps provided.")

            # =============================
            # ESCALATION STATUS
            # =============================
            if escalation:
                st.error(":rotating_light: Escalation Required – Please contact IT support.")
            else:
                st.success(":large_green_circle: No escalation needed. Try the steps above.")

        except Exception as e:
            st.error("Could not connect to n8n webhook.")
            st.write(str(e))