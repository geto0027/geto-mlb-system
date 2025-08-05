from mlb.predict import predict_mlb
from nba.predict import predict_nba
from ncaaf.predict import predict_ncaaf
from nfl.predict import predict_nfl
from soccer.predict import predict_soccer

def route_prediction(sport):
    if sport == "mlb":
        predict_mlb()
    elif sport == "nba":
        predict_nba()
    elif sport == "ncaaf":
        predict_ncaaf()
    elif sport == "nfl":
        predict_nfl()
    elif sport == "soccer":
        predict_soccer()
    else:
        print(f"Unsupported sport: {sport}")