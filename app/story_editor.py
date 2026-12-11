
import streamlit as st

def show_story_editor():
    st.title("Story Editor")
    st.caption("Start with an idea. Develop it into a film.")

    st.session_state.story = st.text_area(
        "Write your story",
        value=st.session_state.story,
        height=300,
        placeholder="Once upon a time..."
    )

    duration = st.slider(
        "Target movie duration (minutes)",
        min_value=1,
        max_value=40,
        value=5
    )

    st.session_state.duration = duration

    st.info(f"Target production length: {duration} minutes")

    if st.button("Save Story"):
        st.success("Story saved in your current session!")
