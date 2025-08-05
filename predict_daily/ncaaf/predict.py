from send_telegram import send_to_telegram

def predict_ncaaf():
    message = """
🏈 *NCAAF Predictions* 🧠

🔥 SUPERMAX: Alabama -7.5 vs LSU  
💰 LOCK: Over 58.5 Total – USC vs Oregon  
📈 BANGER: Texas ML vs Oklahoma  
🔒 VALUE: Michigan Team Total Over 34.5  
"""
    send_to_telegram(message)
