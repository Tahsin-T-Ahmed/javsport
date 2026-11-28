import streamlit as st

from src.services.get_ncaab_efficiency import get_ncaab_efficiency

file = st.file_uploader(
    label="Upload NCAAB Kenpom Data",
    type="csv"
)

if file:
    kenpom_map = get_ncaab_efficiency(file)
    if kenpom_map["error"]:
        st.error(kenpom_map["error"])
    else:
        kenpom = kenpom_map["content"]

        st.write(kenpom)