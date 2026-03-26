# 🌍 WanderBrief — AI Travel Planner

Enter a destination and trip dates. Get a full AI-generated travel brief including itinerary, hidden gems, budget hotels, packing list, budget breakdown, and safety tips.

Built with **Python**, **Streamlit**, and **Google Gemini API**.

---

## Setup

```bash
# 1. Clone / download the project
cd wanderbrief

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your Gemini API key
cp .env.example .env
# Edit .env and paste your key from https://aistudio.google.com

# 4. Run the app
streamlit run app.py
```

---

## Features

- 🗺️ Day-by-day itinerary
- ✅ Must-dos & hidden gems
- 🏨 Budget accommodation suggestions
- 🎒 Packing checklist (weather-aware)
- 💰 Cost breakdown per person
- ⚠️ Destination-specific safety tips
- ⬇️ Download your brief as a .txt file

---

## Tech Stack

| Layer | Tool |
|---|---|
| Language | Python 3.10+ |
| UI | Streamlit |
| AI | Google Gemini 1.5 Flash |
| Config | python-dotenv |

---

## Project Structure

```
wanderbrief/
├── app.py           # Streamlit UI + Gemini API call
├── prompt.py        # Prompt engineering logic
├── .env             # API key (not committed to git)
├── requirements.txt
└── README.md
```

---

## Interview Talking Points

> "I built WanderBrief — a travel planning tool where you enter a destination, dates, and trip style, and it generates a full travel brief using the Gemini API. The interesting part was prompt engineering — structuring the output into sections like itinerary, hidden gems, budget breakdown, and safety tips so it's consistently formatted and actually useful, not just free-flowing text."
