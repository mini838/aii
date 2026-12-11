
import streamlit as st

def show_animation_studio():
    st.title("Animation Studio")
    st.caption("Only approved storyboard shots enter production.")

    approved = [
        shot for shot in st.session_state.shots
        if shot["status"] == "Approved"
    ]

    if not approved:
        st.warning("Approve storyboard shots before production.")
        return

    for shot in approved:
        st.write("🎬", shot["title"])
        st.write(shot["scene"])

    st.info(
        "Animation rendering is the next development stage. "
        "Blender integration will be added here."
    )
