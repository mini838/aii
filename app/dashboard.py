
import streamlit as st

def show_dashboard():
    st.title("FRAMEFORGE")
    st.subheader("Your story. Your characters. Your movie.")

    st.write(
        "A personal filmmaking workspace for creating "
        "storyboards and planning animated productions."
    )

    a, b, c = st.columns(3)

    with a:
        st.metric("Characters", len(st.session_state.characters))

    with b:
        st.metric("Storyboard shots", len(st.session_state.shots))

    with c:
        approved = sum(
            shot["status"] == "Approved"
            for shot in st.session_state.shots
        )
        st.metric("Approved shots", approved)

    st.divider()

    st.subheader("Production workflow")

    steps = [
        "01 — Write your story",
        "02 — Create your characters",
        "03 — Generate storyboard shots",
        "04 — Review and approve shots",
        "05 — Animate approved shots",
        "06 — Export your production"
    ]

    for step in steps:
        st.write("🎞️ " + step)
