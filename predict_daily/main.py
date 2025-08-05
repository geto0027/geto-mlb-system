import json
import base64
from mlb.predict import predict_mlb

def predict_mlb(date: str):
    print(f"✅ Running MLB predictions for {date}")
    # Put your logic here (or keep it empty for now)
    return []

def predictDaily(event, context):
    try:
        if "data" in event:
            message = json.loads(base64.b64decode(event["data"]))
        else:
            message = event

        sport = message.get("sport", "mlb").lower()

        if sport == "mlb":
            predict_mlb()
        else:
            print(f"Unsupported sport: {sport}")

    except Exception as e:
        print(f"Error in predictDaily: {str(e)}")
