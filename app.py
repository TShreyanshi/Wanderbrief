import streamlit as st
from google import genai
from dotenv import load_dotenv
import os
from datetime import date, timedelta
from prompt import build_travel_prompt

# ── Load env ──────────────────────────────────────────────────────────────────
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="WanderBrief — AI Travel Planner",
    page_icon="🌍",
    layout="centered"
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { max-width: 720px; margin: auto; }
    h1 { font-size: 2.2rem !important; font-weight: 700 !important; }
    .subtitle { color: #888; font-size: 1rem; margin-top: -12px; margin-bottom: 24px; }
    .stButton > button {
        background-color: #1a1a1a;
        color: white;
        border-radius: 8px;
        padding: 0.6rem 2rem;
        font-size: 1rem;
        border: none;
        width: 100%;
        transition: background 0.2s;
    }
    .stButton > button:hover { background-color: #333; }
    .result-box {
        background: #f9f9f9;
        border-radius: 12px;
        padding: 24px;
        margin-top: 24px;
        border: 1px solid #eee;
    }
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("# 🌍 WanderBrief")
st.markdown('<p class="subtitle">Enter a destination and get your full AI-powered trip brief in seconds.</p>', unsafe_allow_html=True)
st.divider()

# ── Input form ────────────────────────────────────────────────────────────────
col1, col2 = st.columns([2, 1])

with col1:
    destination = st.text_input(
        "📍 Destination",
        placeholder="e.g. Kyoto, Japan  |  Barcelona  |  Rishikesh, India"
    )

with col2:
    num_people = st.number_input("👥 Travellers", min_value=1, max_value=20, value=1)

col3, col4 = st.columns(2)

with col3:
    start_date = st.date_input("🗓️ Start date", value=date.today() + timedelta(days=7))

with col4:
    end_date = st.date_input("🗓️ End date", value=date.today() + timedelta(days=14))

trip_style = st.selectbox(
    "🎒 Trip style",
    ["Backpacker / Budget", "Mid-range / Comfort", "Cultural & Historical", "Adventure & Outdoors", "Food & Nightlife"]
)

# ── Validation ────────────────────────────────────────────────────────────────
if start_date >= end_date:
    st.warning("End date must be after start date.")

# ── Generate button ───────────────────────────────────────────────────────────
st.markdown("")
generate = st.button("✈️ Generate My Trip Brief")

# ── Generate output ───────────────────────────────────────────────────────────
if generate:
    if not destination.strip():
        st.error("Please enter a destination.")
    elif start_date >= end_date:
        st.error("Fix your dates first.")
    else:
        with st.spinner(f"Planning your trip to {destination}... ✈️"):
            try:

                prompt = build_travel_prompt(
                    destination=destination,
                    start_date=str(start_date),
                    end_date=str(end_date),
                    num_people=num_people,
                    trip_style=trip_style
                )
                
                response = client.models.generate_content(model="gemini-3-flash-preview", contents=prompt)
                brief = response.text

                st.success(f"Your trip brief for **{destination}** is ready!")

                # Download button
                st.download_button(
                    label="⬇️ Download as .txt",
                    data=brief,
                    file_name=f"wanderbrief_{destination.replace(' ', '_').lower()}.txt",
                    mime="text/plain"
                )

                st.divider()

                # Render the brief
                st.markdown(brief)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.info("Check that your GEMINI_API_KEY is set correctly in the .env file.")

# ── Footer ────────────────────────────────────────────────────────────────────
st.divider()
st.markdown('<p style="text-align:center; color:#aaa; font-size:0.85rem;">WanderBrief · Built with Streamlit + Gemini API</p>', unsafe_allow_html=True)
