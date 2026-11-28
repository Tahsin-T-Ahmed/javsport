import streamlit as st

from src.services.get_ncaab_efficiency import get_ncaab_efficiency
from src.services.get_win_trends import get_win_trends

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

        wintrends_map = get_win_trends("https://www.teamrankings.com/ncb/trends/win_trends/")

        if wintrends_map["error"]:
            st.error(wintrends_map["error"])
        else:
            win_trends = wintrends_map["content"]

            st.write(win_trends)