def build_travel_prompt(destination: str, start_date: str, end_date: str, num_people: int, trip_style: str) -> str:
    return f"""
You are an expert travel planner. A user wants to visit {destination}.

Trip details:
- Dates: {start_date} to {end_date}
- Number of travellers: {num_people}
- Trip style: {trip_style}

Generate a detailed, practical travel brief in the following exact format using markdown.
Be specific — use real place names, real areas, realistic cost estimates in USD.

---

## 🗺️ Destination Overview
2-3 sentences about {destination} — what kind of place it is, best time to visit, overall vibe.

---

## 📅 Day-by-Day Itinerary
For each day from {start_date} to {end_date}, provide:
**Day X — [Theme for the day]**
- Morning: [activity + location]
- Afternoon: [activity + location]
- Evening: [activity + location]

---

## ✅ Must-Dos
List 5 absolute must-do experiences (not just tourist spots — include local food, experiences, viewpoints).

---

## 💎 Hidden Gems
List 3-4 lesser-known spots or experiences most tourists miss.

---

## 🏨 Budget Accommodation Options
List 3-4 real hostels, budget hotels or guesthouses in {destination} with:
- Name
- Area/neighbourhood
- Estimated price per night (USD)
- Why it's good for budget travellers

---

## 🎒 Packing & Gear Checklist
Based on the weather and activities typical for {destination} during this travel period, list:
- Essential clothing items
- Footwear
- Gear/accessories
- Documents & essentials

---

## 💰 Budget Breakdown
Estimated total budget per person for this trip:
| Category | Estimated Cost (USD) |
|---|---|
| Accommodation | $ |
| Food (per day) | $ |
| Transport (local) | $ |
| Activities | $ |
| Misc / Buffer | $ |
| **Total** | **$** |

---

## ⚠️ Safety Tips
List 5 specific, practical safety tips for {destination} — not generic advice, but things actually relevant to this destination.

---

Keep the tone friendly, practical, and honest. If something is overrated, say so. If a place is particularly safe or unsafe, mention it.
"""
