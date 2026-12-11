
import streamlit as st

def show_character_manager():
    st.title("Character Library")

    with st.form("character_form"):
        name = st.text_input("Character name")
        appearance = st.text_area("Appearance")
        personality = st.text_area("Personality")
        voice = st.text_input("Voice description")

        submitted = st.form_submit_button("Add Character")

    if submitted:
        if not name.strip():
            st.error("Please enter a character name.")
        else:
            st.session_state.characters.append({
                "name": name,
                "appearance": appearance,
                "personality": personality,
                "voice": voice
            })
            st.success(f"{name} added!")

    st.divider()
    st.subheader("Saved Characters")

    for character in st.session_state.characters:
        with st.expander(character["name"]):
            st.write("Appearance:", character["appearance"])
            st.write("Personality:", character["personality"])
            st.write("Voice:", character["voice"])
