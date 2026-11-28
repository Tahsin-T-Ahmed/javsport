import streamlit as st

def render(
    reason: str
):
    st.info(
        body=f"This match is not worth calculating",
        icon=":material/thumb_down:"
    )
    st.warning(
        body = f"Why? :red[{reason}]",
        icon=":material/sentiment_dissatisfied:"
    )