
import streamlit as st

from app.dashboard import show_dashboard
from app.story_editor import show_story_editor
from app.character_manager import show_character_manager
from app.storyboard import show_storyboard
from app.animation_studio import show_animation_studio
from app.export import show_export

st.set_page_config(
    page_title="FRAMEFORGE",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #10121a;
    color: #f4f4f8;
}
section[data-testid="stSidebar"] {
    background: #171a25;
}
h1, h2, h3 {
    color: #e8eaff;
}
</style>
""", unsafe_allow_html=True)

if "story" not in st.session_state:
    st.session_state.story = ""

if "characters" not in st.session_state:
    st.session_state.characters = []

if "shots" not in st.session_state:
    st.session_state.shots = []

st.sidebar.title("🎬 FRAMEFORGE")
st.sidebar.caption("Your personal AI film studio")

page = st.sidebar.radio(
    "STUDIO",
    [
        "Dashboard",
        "Story Editor",
        "Characters",
        "Storyboard",
        "Animation Studio",
        "Export"
    ]
)

if page == "Dashboard":
    show_dashboard()
elif page == "Story Editor":
    show_story_editor()
elif page == "Characters":
    show_character_manager()
elif page == "Storyboard":
    show_storyboard()
elif page == "Animation Studio":
    show_animation_studio()
elif page == "Export":
    show_export()
