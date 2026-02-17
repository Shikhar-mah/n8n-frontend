import streamlit as st
import requests

# ✅ Your n8n production webhook URL
N8N_FLOW1_URL = "https://munkss.app.n8n.cloud/webhook/laptop-request"

def render():
    st.header("💻 Laptop Inventory Request (Flow 1)")
    st.write("Submit a request. The system will approve/reject based on current stock.")

    with st.form("laptop_request_form"):
        user_name = st.text_input("User Name", placeholder="Enter your name")
        user_email = st.text_input("User Email", placeholder="example@bluealtair.com")
        laptop_type = st.selectbox("Laptop Type", ["Dell", "HP", "Lenovo", "MacBook"])
        requested_quantity = st.number_input("Requested Quantity", min_value=1, step=1)

        submit = st.form_submit_button("Submit Request")

    if submit:
        if not user_name or not user_email:
            st.error("Please fill all required fields.")
            return

        payload = {
            "user_name": user_name,
            "user_email": user_email,
            "laptop_type": laptop_type,
            "requested_quantity": int(requested_quantity),
        }

        try:
            res = requests.post(N8N_FLOW1_URL, json=payload, timeout=60)

            if res.status_code != 200:
                st.error("Request failed (backend error).")
                st.write(res.text)
                return

            data = res.json()

            # ✅ APPROVED
            if data.get("Status") == "Approved":
                st.success("✅ Request Approved!")

                st.markdown(
                    f"""
                    **Laptop Type:** {data.get("Laptop_Type")}  
                    **Quantity Requested:** {data.get("Requested_Quantity")}  
                    """
                )
                st.json(data)

            # ❌ REJECTED
            elif data.get("Status") == "Rejected":
                st.error("❌ Request Rejected (Stock Not Available)")

                st.markdown(
                    f"""
                    **Laptop Type:** {data.get("Laptop_Type")}  
                    **Quantity Requested:** {data.get("Requested_Quantity")}  
                    """
                )

            # ⚠️ Any other response
            # else:
            #     st.warning("Unexpected response from backend.")
            #     st.json(data)

        except Exception as e:
            st.error("Could not connect to n8n webhook.")
            st.write(str(e))