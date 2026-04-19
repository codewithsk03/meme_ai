from modules.trend_engine import get_trending_topic
from modules.caption_engine import generate_caption
from modules.template_engine import (
    add_text_to_meme,
    get_template_type,
    select_template_by_topic
)
from modules.meme_logic import format_caption
from PIL import Image


def generate_meme(topic=None):
    # ---------------------------
    # 1. GET TOPIC
    # ---------------------------
    if not topic:
        topic = get_trending_topic()

    # ---------------------------
    # 2. SELECT TEMPLATE (SMART)
    # ---------------------------
    template_name = select_template_by_topic(topic)

    # Load image
    image = Image.open(f"assets/templates/{template_name}")

    # Detect template type
    template_type = get_template_type(template_name)

    # ---------------------------
    # 3. GENERATE CAPTION (AI)
    # ---------------------------
    ai_caption = generate_caption(topic, template_type)

    # ---------------------------
    # 4. FORMAT CAPTION
    # ---------------------------
    formatted = format_caption(template_type, ai_caption)

# ---------------------------
# 🔥 HANDLE DISTRACTED (DICT)
# ---------------------------
    if isinstance(formatted, dict):
        top_text = formatted   # 👈 pura dict pass hoga
        bottom_text = ""

# ---------------------------
# NORMAL CASE (TUPLE)
# ---------------------------
    else:
        top_text, bottom_text = formatted

    # ---------------------------
    # 5. CREATE MEME
    # ---------------------------
    meme = add_text_to_meme(image, top_text, bottom_text, template_type)

    # ---------------------------
    # 6. RETURN RESULT
    # ---------------------------
    # ---------------------------
# 🔥 CLEAN CAPTION DISPLAY
# ---------------------------
    if isinstance(top_text, dict):

    # 🔥 DISTRACTED
        if "left" in top_text:
            caption_display = f"{top_text['left']} | {top_text['right']}"

    # 🔥 GRU
        elif "p1" in top_text:
            caption_display = f"{top_text['p1']} → {top_text['p4']}"

        else:
            caption_display = "Generated Meme"

    else:
        caption_display = f"{top_text} | {bottom_text}"
    return topic, caption_display, meme