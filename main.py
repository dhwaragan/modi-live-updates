import streamlit as st
from datetime import datetime
import timeago  # Makes the "10 mins ago" text

# --- PAGE CONFIG ---
st.set_page_config(page_title="PM Modi Live", layout="centered")

# --- CUSTOM CSS (Modern UI) ---
st.markdown("""
    <style>
    .stApp {
        background-color: #000000;
    }
    h1, h2, h3, p, span {
        color: #FFFFFF !important;
    }
    /* This makes your news cards look even better in dark mode */
    .news-card {
        background-color: #1E1E1E !important;
        border-left: 5px solid #FF9800 !important;
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- SESSION STATE (Database) ---
if "news_list" not in st.session_state:
    st.session_state.news_list = []

# --- ADMIN AUTH ---
password = st.sidebar.text_input("Admin Key", type="password")
is_admin = (password == "dhwaragan@2026")

# --- ADMIN PANEL: CREATE & EDIT ---
if is_admin:
    st.sidebar.success("Admin Mode: Active")
    with st.sidebar.expander("📢 Post / Edit News"):
        title = st.text_input("Headline")
        img = st.file_uploader("Upload Image", type=['jpg', 'png'])

        if st.button("Broadcast Update"):
            new_entry = {
                "id": len(st.session_state.news_list),
                "title": title,
                "image": img,
                "time": datetime.now()
            }
            st.session_state.news_list.insert(0, new_entry)
            st.rerun()

# --- THE LIVE FEED ---
st.title("🚩 PM Modi Live Feed")

if not st.session_state.news_list:
    st.info("Waiting for live updates...")

for i, post in enumerate(st.session_state.news_list):
    # Calculate Relative Time (e.g., 5 mins ago)
    now = datetime.now()
    relative_time = timeago.format(post["time"], now)

    # Modern UI Card
    with st.container():
        st.markdown(f"""
            <div class="news-card">
                <p class="time-text">🔴 LIVE • {relative_time}</p>
                <h3>{post['title']}</h3>
            </div>
        """, unsafe_allow_html=True)

        if post["image"]:
            st.image(post["image"], use_container_width=True)

        # ADMIN ONLY: DELETE BUTTON
        if is_admin:
            if st.button(f"🗑️ Delete Post {i}", key=f"del_{i}"):
                st.session_state.news_list.pop(i)
                st.rerun()
        st.divider()