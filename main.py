import streamlit as st
import pandas as pd

st.title("Data Processing")

uploaded_file = st.file_uploader("Upload  CSV", type=["csv"])

if uploaded_file is not None:
    # Load Apollo export
    apollo_df = pd.read_csv(uploaded_file)

    st.subheader("Preview of Apollo Data")
    st.write(apollo_df.head())

    # Map Apollo columns to Lead CSV format
    lead_df = pd.DataFrame()
    lead_df["first_name"] = apollo_df.get("First Name", "")
    lead_df["last_name"] = apollo_df.get("Last Name", "")
    lead_df["company"] = apollo_df.get("Company Name", "")
    lead_df["email"] = apollo_df.get("Email", "")
    lead_df["phone"] = apollo_df.get("Phone Number", "")

    st.subheader("Converted Lead Data")
    st.write(lead_df.head())

    # Convert to CSV
    csv = lead_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Lead CSV",
        data=csv,
        file_name="lead.csv",
        mime="text/csv",
    )
