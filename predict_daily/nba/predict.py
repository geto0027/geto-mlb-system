from send_telegram import send_to_telegram

def predict_nba():
    message = """
🏀 *NBA Predictions* 🔥

💎 SUPERMAX: Celtics -6.5 vs Heat  
💰 LOCK: Over 228.5 Total – Kings vs Suns  
📊 BANGER: Knicks ML vs Raptors  
🧠 VALUE: Warriors Team Total Over 115.5  
"""
    send_to_telegram(message)
