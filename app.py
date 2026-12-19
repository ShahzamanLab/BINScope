import os
import streamlit as st
import pandas as pd

from dotenv import load_dotenv
from src.data_processor import load_bins
from src.classifier import classify_bins

load_dotenv()

API_KEY = os.getenv("BINLIST_API_KEY")

st.set_page_config(
    page_title="BIN Classification System",
    page_icon="",
    layout="wide"
)

st.title("BIN Classification Dashboard")
st.caption("Bank, network, card type and country identification")

if not API_KEY:
    st.error("API key missing. Check your .env file.")
    st.stop()

st.sidebar.header("Project Information")
st.sidebar.write("BINList API")
st.sidebar.write("Modular Python Architecture")

uploaded_file = st.file_uploader(
    "Upload BIN-only CSV",
    type=["csv"]
)

if uploaded_file:

    try:
        df = load_bins(uploaded_file)

        st.success("BIN file validated successfully.")

        col1, col2 = st.columns(2)

        col1.metric("Unique BINs", len(df))
        col2.metric("Invalid / duplicate entries removed",
                    "See original file")

        st.subheader("BIN Preview")
        st.dataframe(df.head(10), use_container_width=True)

        if st.button("Start Classification", type="primary"):

            progress = st.progress(0)
            status = st.empty()

            def update_progress(value):
                progress.progress(value)
                status.write(
                    f"Processing: {int(value * 100)}%"
                )

            with st.spinner("Looking up BIN information..."):
                results = classify_bins(
                    df["BIN"].tolist(),
                    API_KEY,
                    update_progress
                )

            st.session_state["results"] = results

            status.success("Classification completed.")

    except Exception as error:
        st.error(f"Error: {error}")


if "results" in st.session_state:

    results = st.session_state["results"]

    st.divider()
    st.subheader("Classification Results")

    total = len(results)
    successful = (results["Status"] == "Success").sum()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total BINs", total)
    col2.metric("Successful", int(successful))
    col3.metric("Failed / Unknown", total - int(successful))

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    csv_data = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Classification CSV",
        data=csv_data,
        file_name="classified_bins.csv",
        mime="text/csv"
    )