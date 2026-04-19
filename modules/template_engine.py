from PIL import Image, ImageDraw, ImageFont
import os
import random

TEMPLATE_DIR = "assets/templates"

# ---------------------------
# 🔹 STATIC TEXT BOXES (NON-DRAKE)
# ---------------------------
TEXT_BOXES = {
    "distracted": {
        "left": (50, 250, 250, 120),
        "center": (300, 200, 200, 100),
        "right": (520, 250, 250, 120)
    },

    "buttons": {
        "top": (110, 150, 240, 140),
        "bottom": (420, 160, 240, 140)
    },

    "doge": {
        "top": (50, 20, 500, 120),
        "bottom": (50, 400, 500, 120)
    },

    # 🔥🔥🔥 FINAL BRAIN FIX (RIGHT SIDE PERFECT FIT)
    "brain": {
        "p1": (450, 20, 350, 120),
        "p2": (450, 180, 350, 120),
        "p3": (450, 360, 350, 120),
        "p4": (450, 540, 350, 120)
    },

    "changemymind": {
        "top": (200, 160, 550, 110)
    },

    "skeleton": {
        "top": (320, 40, 700, 150)
    },

    "gru": {
        "top": (350, 40, 650, 180),
        "bottom": (350, 320, 650, 180)
    },

    "cat": {
        "top": (20, 100, 320, 150),
        "bottom": (420, 350, 350, 150)
    },

    "onedoesnot": {
        "top": (100, 20, 500, 120),
        "bottom": (100, 400, 500, 150)
    }
}


# ---------------------------
# 🔥 DYNAMIC DRAKE BOXES
# ---------------------------
def get_drake_boxes(width, height):
    return {
        "top": (
            int(width * 0.50),
            int(height * 0.10),
            int(width * 0.45),
            int(height * 0.25)
        ),
        "bottom": (
            int(width * 0.50),
            int(height * 0.60),
            int(width * 0.45),
            int(height * 0.25)
        )
    }


# ---------------------------
# 🔹 TEMPLATE SELECTION
# ---------------------------
def select_template_by_topic(topic):
    topic = topic.lower()

    if any(word in topic for word in ["love", "crush", "relationship"]):
        return "distracted.jpg"

    elif any(word in topic for word in ["study", "vs", "better", "choice"]):
        return "drake.jpg"

    elif any(word in topic for word in ["confuse", "decision", "option"]):
        return "buttons.jpg"

    elif any(word in topic for word in ["wait", "loading", "delay"]):
        return "skeleton.jpg"

    elif any(word in topic for word in ["plan", "strategy"]):
        return "gru.jpg"

    elif any(word in topic for word in ["opinion", "think", "believe"]):
        return "changemymind.jpg"

    elif any(word in topic for word in ["level", "smart", "brain"]):
        return "brain.jpg"

    elif any(word in topic for word in ["fight", "argue", "debate"]):
        return "cat.jpg"

    elif any(word in topic for word in ["hard", "impossible"]):
        return "onedoesnot.jpg"

    elif any(word in topic for word in ["funny", "reaction"]):
        return "doge.jpg"

    else:
        files = [f for f in os.listdir(TEMPLATE_DIR) if f.endswith(".jpg")]
        return random.choice(files)


# ---------------------------
# 🔹 TEMPLATE TYPE
# ---------------------------
def get_template_type(template_name):
    for key in ["drake"] + list(TEXT_BOXES.keys()):
        if key in template_name:
            return key
    return "generic"


# ---------------------------
# 🔹 TEXT FITTING
# ---------------------------
def draw_text_in_box(draw, text, box, template_type="generic"):
    x, y, w, h = box

    if template_type == "changemymind":
        font_size = 35
    else:
        font_size = 50

    while font_size > 18:
        try:
            font = ImageFont.truetype("assets/fonts/impact.ttf", font_size)
        except:
            font = ImageFont.load_default()

        lines = wrap_text(text, font, w, draw)

        total_height = sum(
            draw.textbbox((0, 0), line, font=font)[3] for line in lines
        )

        if total_height <= h:
            break

        font_size -= 2

    current_y = y + (h - total_height) // 2

    for line in lines:
        text_width = draw.textbbox((0, 0), line, font=font)[2]

        text_x = x + (w - text_width) // 2

        draw_text_with_outline(draw, line.upper(), (text_x, current_y), font, thickness=2)

        current_y += draw.textbbox((0, 0), line, font=font)[3] + 10


# ---------------------------
# 🔹 MAIN RENDER
# ---------------------------
def add_text_to_meme(image, top_text="", bottom_text="", template_type="generic"):
    draw = ImageDraw.Draw(image)

    width, height = image.size

    if template_type == "drake":
        boxes = get_drake_boxes(width, height)
    else:
        boxes = TEXT_BOXES.get(template_type)

    if template_type == "distracted" and isinstance(top_text, dict):
        draw_text_in_box(draw, top_text["left"], boxes["left"])
        draw_text_in_box(draw, top_text["center"], boxes["center"])
        draw_text_in_box(draw, top_text["right"], boxes["right"])

    elif template_type == "gru" and isinstance(top_text, dict):
        top_combined = f"{top_text['p1']}\n{top_text['p2']}"
        bottom_combined = f"{top_text['p3']}\n{top_text['p4']}"

        draw_text_in_box(draw, top_combined, boxes["top"])
        draw_text_in_box(draw, bottom_combined, boxes["bottom"])

    # 🔥🔥🔥 BRAIN FINAL RENDER FIX
    elif template_type == "brain" and isinstance(top_text, dict):
        draw_text_in_box(draw, top_text["p1"], boxes["p1"])
        draw_text_in_box(draw, top_text["p2"], boxes["p2"])
        draw_text_in_box(draw, top_text["p3"], boxes["p3"])
        draw_text_in_box(draw, top_text["p4"], boxes["p4"])

    elif boxes:
        if "top" in boxes:
            draw_text_in_box(draw, top_text, boxes["top"], template_type)
        if "bottom" in boxes:
            draw_text_in_box(draw, bottom_text, boxes["bottom"])

    else:
        try:
            font = ImageFont.truetype("assets/fonts/impact.ttf", 40)
        except:
            font = ImageFont.load_default()

        draw_text_with_outline(draw, top_text.upper(), (50, 20), font)
        draw_text_with_outline(draw, bottom_text.upper(), (50, height - 100), font)

    return image


# ---------------------------
# 🔹 WORD WRAP
# ---------------------------
def wrap_text(text, font, max_width, draw):
    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = current_line + " " + word if current_line else word
        w = draw.textbbox((0, 0), test_line, font=font)[2]

        if w <= max_width:
            current_line = test_line
        else:
            lines.append(current_line)
            current_line = word

    if current_line:
        lines.append(current_line)

    return lines


# ---------------------------
# 🔹 OUTLINE TEXT
# ---------------------------
def draw_text_with_outline(draw, text, position, font, thickness=2):
    x, y = position

    for dx in range(-thickness, thickness + 1):
        for dy in range(-thickness, thickness + 1):
            draw.text((x + dx, y + dy), text, font=font, fill="black")

    draw.text((x, y), text, font=font, fill="white")