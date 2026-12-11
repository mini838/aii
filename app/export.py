
import streamlit as st
import json

def show_export():
    st.title("Production Export")

    project = {
        "story": st.session_state.story,
        "duration_minutes": st.session_state.get("duration", 5),
        "characters": st.session_state.characters,
        "storyboard": st.session_state.shots
    }

    data = json.dumps(project, indent=4)

    st.download_button(
        "Download Production Plan",
        data=data,
        file_name="frameforge_production.json",
        mime="application/json"
    )

    st.success("Your production plan is ready to export.")
