import streamlit as st
from io import BytesIO
from services.meme_generator import generate_meme
from config.settings import APP_NAME

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title=APP_NAME,
    page_icon="😂",
    layout="centered"   # 🔥 FIX: no wide stretch
)

# ---------------------------
# CUSTOM CSS (BETTER UI)
# ---------------------------
st.markdown("""
<style>
.block-container {
    max-width: 900px;
    margin: auto;
}
h1 {
    text-align: center;
}
.subtitle {
    text-align: center;
    color: gray;
    margin-bottom: 20px;
}
.stButton>button {
    background: linear-gradient(90deg, #ff4b2b, #ff416c);
    color: white;
    border-radius: 8px;
    height: 45px;
    font-size: 16px;
}
.card {
    padding: 15px;
    border-radius: 12px;
    background-color: #161b22;
    margin-top: 20px;
}
.footer {
    text-align: center;
    color: gray;
    font-size: 13px;
    margin-top: 40px;
}
</style>
""", unsafe_allow_html=True)

# ---------------------------
# HEADER
# ---------------------------
st.markdown("<h1>😂 AI Meme Intelligence Tool</h1>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Generate smart, trending memes using AI + Templates</div>", unsafe_allow_html=True)

st.divider()

# ---------------------------
# INPUT SECTION
# ---------------------------
st.subheader("🎯 Generate Meme")

mode = st.radio(
    "Choose Mode",
    ["Auto Trend", "Manual Input"],
    horizontal=True
)

if mode == "Manual Input":
    topic = st.text_input("Enter topic")
else:
    topic = None

generate = st.button("🚀 Generate Meme")

# ---------------------------
# GENERATE MEME
# ---------------------------
if generate:
    with st.spinner("Generating..."):
        topic, caption, image = generate_meme(topic)

    st.success("✅ Meme Generated!")

    # CARD VIEW
    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.markdown(f"🔥 **Topic:** `{topic}`")

    # 🔥 FIX: Better image display
    st.image(image, use_container_width=False, width=600)

    st.markdown(f"**Caption:** {caption}")

    st.markdown("</div>", unsafe_allow_html=True)

    # DOWNLOAD
    img_bytes = BytesIO()
    image.save(img_bytes, format="PNG")

    st.download_button(
        "📥 Download Meme",
        data=img_bytes.getvalue(),
        file_name="meme.png"
    )

# ---------------------------
# FOOTER
# ---------------------------
st.markdown("""
<div class="footer">
🚀 AI Meme Intelligence System <br>
Built with Streamlit | © 2026
</div>
""", unsafe_allow_html=True)


# python -m streamlit run app.py