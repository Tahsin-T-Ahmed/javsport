import streamlit as st

def render(
    full_name: str,
    nickname: str,
    role: str,
    img_path: str,
    img_caption: str | None = None,
    contact: str | None = None,
    linkedin_url: str | None = None
):
    st.markdown(f"""
        <div style='display:flex; justify-content: space-evenly; align-items: center'>
            <span style='font-size: 2em; color: violet;'>{nickname}</span>
        </div>
        """,
        unsafe_allow_html=True
    )
    st.markdown(
        body=f":orange[{role}]",
        text_alignment="center",
        anchors=False
    )

    if img_caption:
        st.image(
            image=f"{img_path}",
            width="stretch",
            caption=img_caption
        )
    else:
        st.image(
            image=f"{img_path}",
            width="stretch"
        )

    if contact:
        st.markdown(
            body=f"Contact: {contact}",
            text_alignment="center",
            anchors=False
        )

    if linkedin_url:
        st.markdown(
            body=f"LinkedIn: [{full_name}]({linkedin_url})",
            text_alignment="center",
            anchors=False
        )