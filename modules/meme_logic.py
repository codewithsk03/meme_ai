def format_caption(template_type, ai_text):
    if not ai_text:
        return "", ""

    # ---------------------------
    # 🔹 CLEAN TEXT
    # ---------------------------
    ai_text = ai_text.replace("Caption:", "").strip()

    lines = ai_text.split("\n")
    lines = [line.strip().rstrip(".,!") for line in lines if line.strip()]

    # Helper → limit words
    def short(text, max_words=4):
        return " ".join(text.split()[:max_words])

    # ---------------------------
    # 🔹 DRAKE + BUTTONS (2 TEXT)
    # ---------------------------
    if template_type in ["drake", "buttons"]:
        if len(lines) >= 2:
            return short(lines[0]), short(lines[1])
        else:
            words = ai_text.split()
            mid = len(words) // 2
            return short(" ".join(words[:mid])), short(" ".join(words[mid:]))

    # ---------------------------
    # 🔥 DISTRACTED (3 TEXT SYSTEM)
    # ---------------------------
    elif template_type == "distracted":
        if len(lines) >= 2:
            current = short(lines[0])       # girlfriend
            distraction = short(lines[1])   # new girl
        else:
            words = ai_text.split()
            mid = len(words) // 2
            current = short(" ".join(words[:mid]))
            distraction = short(" ".join(words[mid:]))

        return {
            "left": distraction,   # 🔴 red dress girl
            "center": "ME",        # 👨 boy
            "right": current       # 👩 girlfriend
        }

    # ---------------------------
    # 🔹 CAT (ARGUMENT STYLE)
    # ---------------------------
    elif template_type == "cat":
        if len(lines) >= 2:
            top, bottom = lines[0], lines[1]
        else:
            words = ai_text.split()
            mid = len(words) // 2
            top = " ".join(words[:mid])
            bottom = " ".join(words[mid:])

        return short(top), short(bottom)

    # ---------------------------
    # 🔹 DOGE (REACTION)
    # ---------------------------
    elif template_type == "doge":
        return "WOW", short(ai_text, 6)

    # ---------------------------
    # 🔹 BRAIN (LEVEL STYLE)
    # ---------------------------
    # ---------------------------
# 🔹 BRAIN (LEVEL STYLE) ✅ FIXED
# ---------------------------
    elif template_type == "brain":

    # 🔥 if AI gives proper 4 lines
        if len(lines) >= 4:
            return {
                "p1": short(lines[0]),
                "p2": short(lines[1]),
                "p3": short(lines[2]),
                "p4": short(lines[3])
            }

    # 🔥 fallback → split into 4
        words = ai_text.split()
        chunk = max(1, len(words)//4)

        return {
            "p1": short(" ".join(words[:chunk])),
            "p2": short(" ".join(words[chunk:2*chunk])),
            "p3": short(" ".join(words[2*chunk:3*chunk])),
            "p4": short(" ".join(words[3*chunk:]))
        }

    # ---------------------------
    # 🔹 CHANGE MY MIND
    # ---------------------------
    elif template_type == "changemymind":
        ai_text = ai_text.lower()

    # 🔥 remove unwanted words
        ai_text = ai_text.replace("change my mind", "")
        ai_text = ai_text.replace("changemymind", "")

        return short(ai_text.strip(), 5), ""

    # ---------------------------
    # 🔹 SKELETON
    # ---------------------------
    elif template_type == "skeleton":
        return short(ai_text), ""

    # ---------------------------
    # 🔹 GRU (PLAN → FAIL)
    # ---------------------------
    elif template_type == "gru":
        if len(lines) >= 4:
            return {
                "p1": short(lines[0]),
                "p2": short(lines[1]),
                "p3": short(lines[2]),
                "p4": short(lines[3])
            }

    # fallback (auto split)
        words = ai_text.split()
        chunk = max(1, len(words)//4)

        return {
            "p1": short(" ".join(words[:chunk])),
            "p2": short(" ".join(words[chunk:2*chunk])),
            "p3": short(" ".join(words[2*chunk:3*chunk])),
            "p4": short(" ".join(words[3*chunk:]))
        }

    # ---------------------------
    # 🔹 ONE DOES NOT SIMPLY
    # ---------------------------
    elif template_type == "onedoesnot":
        return "ONE DOES NOT", short(ai_text, 5)

    # ---------------------------
    # 🔹 DEFAULT
    # ---------------------------
    if len(lines) >= 2:
        return short(lines[0]), short(lines[1])

    return short(ai_text), ""