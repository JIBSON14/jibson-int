import streamlit as st
import json
import os
from datetime import datetime

st.set_page_config(page_title="Life Intelligence V10", layout="wide")

st.title("🧠 Life Intelligence System V10")
st.caption("Elite Human Profiling + Prediction Engine")

# ================= DATABASE =================
DB_FILE = "v10_profiles.json"

def load_db():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r") as f:
            return json.load(f)
    return {}

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)

db = load_db()

# ================= SESSION =================
if "history" not in st.session_state:
    st.session_state.history = []

# ================= UI =================
mode = st.selectbox("Select Mode", [
    "Normal Analysis",
    "Deep Profile",
    "Risk Detection"
])

user_input = st.text_area("Describe person / situation")

consistency = st.slider("Consistency", 1, 10)

# ================= CORE ENGINE =================
def scoring_engine(text):
    text = text.lower()

    score = 0
    traits = []
    risks = []
    patterns = []

    # --- POSITIVE ---
    if "discipline" in text:
        score += 3
        traits.append("Discipline")

    if "focused" in text:
        score += 2
        traits.append("Focus")

    if "consistent" in text:
        score += 3
        traits.append("Consistency")

    if "smart" in text:
        score += 2
        traits.append("Intelligence")

    # --- NEGATIVE ---
    if "lazy" in text:
        score -= 3
        risks.append("Laziness")

    if "impulsive" in text:
        score -= 2
        risks.append("Impulsiveness")

    if "anger" in text:
        score -= 2
        risks.append("Emotional Instability")

    if "insecure" in text:
        score -= 2
        risks.append("Insecurity")

    # --- PATTERNS ---
    if "always" in text:
        patterns.append("Strong Habit Loop")
        score += 2

    if "sometimes" in text:
        patterns.append("Inconsistency")
        score -= 1

    return score, traits, risks, patterns

# ================= AI RESPONSE =================
def generate_output(score, traits, risks, patterns, mode):

    base = f"Score: {round(score,2)}\n\n"

    if mode == "Normal Analysis":
        return base + f"""
Personality Traits: {traits}
Risks: {risks}

Prediction:
Behavior will likely continue in same direction.
"""

    elif mode == "Deep Profile":
        return base + f"""
Psychological Profile:
- Traits: {traits}
- Patterns: {patterns}

Weak Points:
{risks}

Future Projection:
If unchanged, this person will reinforce these habits over time.
"""

    elif mode == "Risk Detection":
        return base + f"""
⚠️ RISK REPORT

Detected Risks:
{risks}

Danger Level:
{"HIGH" if score < 0 else "MODERATE" if score < 5 else "LOW"}

Recommendation:
Reduce emotional triggers and bad environment immediately.
"""

# ================= RUN =================
if st.button("🧠 Run Analysis"):

    if user_input:
        base_score, traits, risks, patterns = scoring_engine(user_input)

        final_score = base_score * (consistency / 5)

        output = generate_output(final_score, traits, risks, patterns, mode)

        st.subheader("📊 Result")
        st.write(output)

        # Save
        key = f"profile_{len(db)+1}"
        db[key] = {
            "input": user_input,
            "score": final_score,
            "mode": mode,
            "time": str(datetime.now())
        }
        save_db(db)

        st.success("Saved to database")

        # History
        st.session_state.history.append((user_input, output))

    else:
        st.warning("Enter input")

# ================= HISTORY =================
st.divider()
st.subheader("🗂 History")

for h in st.session_state.history[::-1]:
    st.write("🧑", h[0])
    st.write("🤖", h[1])
    st.write("---")

# ================= DATABASE =================
st.divider()
st.subheader("📂 Database")

if db:
    choice = st.selectbox("Select Profile", list(db.keys()))
    st.json(db[choice])
else:
    st.write("Empty database")