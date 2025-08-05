import requests
import os

def run():
    return "⚽ Soccer predictions not implemented yet."

def predictSoccer(request):
    token = os.environ.get('TELEGRAM_TOKEN')
    chat_id = os.environ.get('TELEGRAM_CHAT_ID')

    message = '@Geto Soccer Model Placeholder — real picks soon.'
    url = f"https://api.telegram.org/bot{token}/sendMessage"

    response = requests.post(url, data={"chat_id": chat_id, "text": message})
    return f"Soccer picks sent! Status code: {response.status_code}"
