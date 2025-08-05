from send_telegram import send_to_telegram

def predict_nfl():
    message = """
🏈 *NFL Predictions* 🔥

💎 SUPERMAX: 49ers -3.5 vs Seahawks  
💰 LOCK: Over 47.5 Total – Chiefs vs Bills  
📊 BANGER: Cowboys ML vs Eagles  
🧠 VALUE: Ravens Team Total Over 26.5  
"""
    send_to_telegram(message)
