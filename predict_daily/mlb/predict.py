
from send_telegram import send_to_telegram

def predict_mlb(date: str):
    print(f"✅ Running MLB predictions for {date}")
    # You can replace this with real prediction logic later
    return []

def predict_mlb_real():
    # Simulated data (replace with model output later)
    predictions = [
        {"matchup": "Yankees vs Red Sox", "market": "Moneyline", "pick": "Yankees ML", "tier": "SUPERMAX"},
        {"matchup": "Dodgers vs Padres", "market": "Spread", "pick": "Dodgers -1.5", "tier": "LOCK"},
        {"matchup": "Cubs vs Brewers", "market": "Total", "pick": "Over 8.5", "tier": "BANGER"},
        {"matchup": "Mets vs Braves", "market": "Team Total", "pick": "Braves Team Total Over 4.5", "tier": "VALUE"},
    ]

    tier_emojis = {
        "SUPERMAX": "💎",
        "LOCK": "🔥",
        "BANGER": "🚀",
        "VALUE": "🧱",
    }

    message_lines = ["🧠 GETO MLB PICKS"]
    for p in predictions:
        emoji = tier_emojis.get(p["tier"], "✅")
        line = f"{emoji} {p['tier']}: {p['pick']} ({p['matchup']})"
        message_lines.append(line)

    final_message = "\n".join(message_lines)
    send_to_telegram(final_message)

# Needed for dispatcher
def predict():
    predict_mlb_real()
