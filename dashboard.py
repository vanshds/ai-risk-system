import streamlit as st
import requests

st.title("📊 AI Financial Risk Dashboard")

# Button to fetch data
if st.button("Fetch Live Risk Data"):
    response = requests.get("http://127.0.0.1:8000/live-risk")
    data = response.json()

    for item in data:
        st.subheader(item["news"])
        
        # Color coding
        if item["risk"] == "HIGH":
            st.error(f"Risk: {item['risk']}")
        elif item["risk"] == "MEDIUM":
            st.warning(f"Risk: {item['risk']}")
        else:
            st.success(f"Risk: {item['risk']}")

        st.write("**Reasons:**")
        for reason in item["reasons"]:
            st.write(f"- {reason}")