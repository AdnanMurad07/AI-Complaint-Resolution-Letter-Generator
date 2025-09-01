import streamlit as st
from utils import generate_resolution_letter

st.set_page_config(page_title="AI Complaint-to-Resolution Letter Generator", layout="centered")

st.title("📩 AI Complaint-to-Resolution Letter Generator")

st.write("Generate professional complaint resolution letters using AI (offline with HuggingFace).")

with st.form("complaint_form"):
    customer_name = st.text_input("Customer Name")
    company_name = st.text_input("Company Name")
    complaint = st.text_area("Complaint Details")
    resolution = st.text_area("Resolution Provided")

    submitted = st.form_submit_button("Generate Letter")

if submitted:
    if not (customer_name and company_name and complaint and resolution):
        st.warning("⚠️ Please fill all fields before generating.")
    else:
        with st.spinner("Generating letter..."):
            letter = generate_resolution_letter(customer_name, company_name, complaint, resolution)

        st.success("✅ Letter generated successfully!")
        st.text_area("Generated Resolution Letter", letter, height=400)

        st.download_button(
            label="📥 Download Letter",
            data=letter,
            file_name=f"resolution_letter_{customer_name}.txt",
            mime="text/plain"
        )
