from google import genai
import os
from dotenv import load_dotenv
from utils.logger import log_error, log_info

# ---------------------------
# LOAD ENV
# ---------------------------
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ---------------------------
# INIT CLIENT
# ---------------------------
client = genai.Client(api_key=GEMINI_API_KEY)

# ---------------------------
# 🔥 MULTI-MODEL FALLBACK
# ---------------------------
MODELS = [
    "models/gemini-2.5-flash",
    "models/gemini-2.0-flash",
    "models/gemini-flash-latest"
]


def generate_caption(topic, template_type="generic"):
    if not GEMINI_API_KEY:
        print("⚠️ No Gemini API key found")
        return fallback_caption(topic, template_type)

    # ---------------------------
    # TEMPLATE RULES
    # ---------------------------
    template_rules = {
        "drake": "Return EXACTLY 2 lines: bad choice vs better choice",
        "distracted": "Return EXACTLY 2 lines: line1=current (girlfriend), line2=distraction (new girl)",
        "buttons": "Return EXACTLY 2 lines: option A vs option B",
        "cat": "Return EXACTLY 2 lines: calm vs aggressive",
        "doge": "Return ONE funny reaction line",

        # 🔥🔥🔥 FIXED BRAIN
        "brain": "Return EXACTLY 4 short lines showing progression from low IQ to high IQ",

        "gru": "Return 2 lines: plan vs unexpected result",
        "skeleton": "Return ONE line about waiting",
        "changemymind": "Return ONE bold opinion",
        "onedoesnot": "Return ONE difficult/impossible statement"
    }

    rule = template_rules.get(template_type, "short funny meme")

    # ---------------------------
    # PROMPT
    # ---------------------------
    prompt = f"""
You are a viral meme creator.

Topic: {topic}
Template: {template_type}

STRICT RULES:
- {rule}
- Max 4 words per line
- Be funny and relatable
- NO explanation
- ONLY output meme text
- Use newline for multiple lines

Example:
Study basics
Study smart
Study advanced
Become genius
"""

    # ---------------------------
    # 🔥 TRY MULTIPLE MODELS
    # ---------------------------
    caption = call_gemini(prompt)

    if not caption:
        return fallback_caption(topic, template_type)

    caption = clean_caption(caption)

    # 🔥 APPLY FORMAT ENFORCER
    caption = enforce_format(caption, template_type)

    if not caption or len(caption) < 3:
        return fallback_caption(topic, template_type)

    log_info(f"Gemini caption: {caption}")
    return caption


# ---------------------------
# 🔥 MULTI-MODEL CALL
# ---------------------------
def call_gemini(prompt):
    for model in MODELS:
        try:
            print(f"⚡ Using model: {model}")

            response = client.models.generate_content(
                model=model,
                contents=prompt
            )

            if hasattr(response, "text") and response.text:
                return response.text.strip()

            elif hasattr(response, "candidates"):
                return response.candidates[0].content.parts[0].text.strip()

        except Exception as e:
            print(f"⚠️ {model} failed:", e)

    return None


# ---------------------------
# 🔹 CLEAN OUTPUT
# ---------------------------
def clean_caption(text):
    text = text.replace("Caption:", "").strip()
    text = text.replace("❌", "").replace("✅", "")
    return text


# ---------------------------
# 🔥 FORMAT ENFORCER (UPDATED)
# ---------------------------
def enforce_format(text, template_type):
    lines = [l.strip() for l in text.split("\n") if l.strip()]

    # 🔥🔥🔥 FIXED BRAIN (FORCE 4 LINES)
    if template_type == "brain":
        if len(lines) >= 4:
            return "\n".join(lines[:4])

        # auto-expand if less lines
        words = text.split()
        chunk = max(1, len(words)//4)

        return "\n".join([
            " ".join(words[:chunk]),
            " ".join(words[chunk:2*chunk]),
            " ".join(words[2*chunk:3*chunk]),
            " ".join(words[3*chunk:])
        ])

    # force 2 lines
    if template_type in ["drake", "distracted", "buttons", "cat", "gru"]:
        return "\n".join(lines[:2])

    # force 1 line
    if template_type in ["doge", "skeleton", "changemymind"]:
        return lines[0] if lines else ""

    return text


# ---------------------------
# 🔥 SMART FALLBACK SYSTEM
# ---------------------------
def fallback_caption(topic, template_type):
    topic = topic.lower()

    if template_type == "drake":
        return "Study all day\nWatch reels"

    elif template_type == "distracted":
        return "My goals\nScrolling reels"

    elif template_type == "buttons":
        return "Study now\nSleep more"

    elif template_type == "cat":
        return "I was calm\nNow chaos"

    elif template_type == "doge":
        return "WOW such stress"

    # 🔥🔥🔥 FIXED BRAIN FALLBACK
    elif template_type == "brain":
        return "Basic thinking\nSmart thinking\nAdvanced thinking\nGenius mode"

    elif template_type == "gru":
        return "Perfect plan\nEverything breaks"

    elif template_type == "skeleton":
        return "Still waiting results"

    elif template_type == "changemymind":
        return f"{topic} is overrated"

    elif template_type == "onedoesnot":
        return "ONE DOES NOT\nStudy before exam"

    return f"When {topic} hits hard 💀"