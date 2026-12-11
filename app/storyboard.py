
import streamlit as st

def show_storyboard():
    st.title("Storyboard Studio")
    st.caption("You have the final approval on every shot.")

    with st.form("shot_form"):
        title = st.text_input("Shot title")
        scene = st.text_area("Scene description")
        characters = st.text_input("Character names")
        camera = st.selectbox(
            "Camera angle",
            ["Wide shot", "Medium shot", "Close-up",
             "Over-the-shoulder", "Low angle", "High angle"]
        )
        movement = st.text_input("Camera movement")
        lighting = st.selectbox(
            "Lighting",
            ["Natural", "Cinematic", "Dramatic",
             "Soft", "Dark"]
        )
        duration = st.slider("Shot duration (seconds)", 2, 30, 8)

        submitted = st.form_submit_button("Create Storyboard Shot")

    if submitted:
        if not title.strip() or not scene.strip():
            st.error("A title and scene description are required.")
        else:
            st.session_state.shots.append({
                "title": title,
                "scene": scene,
                "characters": characters,
                "camera": camera,
                "movement": movement,
                "lighting": lighting,
                "duration": duration,
                "status": "Pending"
            })
            st.success("Storyboard shot created!")

    st.divider()
    st.subheader("Storyboard Review")

    for i, shot in enumerate(st.session_state.shots):
        with st.expander(f"Shot {i+1}: {shot['title']}"):
            st.write(shot["scene"])
            st.write("Characters:", shot["characters"])
            st.write("Camera:", shot["camera"])
            st.write("Movement:", shot["movement"])
            st.write("Lighting:", shot["lighting"])
            st.write("Duration:", shot["duration"], "seconds")
            st.write("Status:", shot["status"])

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Approve", key=f"approve_{i}"):
                    shot["status"] = "Approved"
                    st.rerun()

            with col2:
                if st.button("Reject", key=f"reject_{i}"):
                    shot["status"] = "Rejected"
                    st.rerun()
