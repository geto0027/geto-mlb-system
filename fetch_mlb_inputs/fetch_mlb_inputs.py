import datetime
import pandas as pd
import numpy as np
from pybaseball import schedule_and_record, team_batting, team_pitching
from google.cloud import storage

def fetch_today_games_and_stats():
    today = datetime.date.today()
    year = today.year

    # Sample of key teams (to catch today’s games efficiently)
    teams_to_check = ['ATL', 'HOU', 'LAD', 'NYY', 'BOS', 'TOR', 'PHI', 'CHC', 'SDP', 'SFG']

    # Step 1: Pull full schedule and filter today's games
    all_schedules = pd.concat([schedule_and_record(year, team) for team in teams_to_check], ignore_index=True)
    all_schedules['Date'] = pd.to_datetime(all_schedules['Date'], errors='coerce')
    today_games = all_schedules[all_schedules['Date'].dt.date == today]

    if today_games.empty:
        print("⚠️ No games found for today.")
        return

    # Step 2: Extract teams playing today
    teams = pd.unique(today_games['Tm'].dropna().tolist() + today_games['Opponent'].dropna().tolist())

    # Step 3: Fetch stats
    batting = team_batting(year)
    pitching = team_pitching(year)
    batting = batting[batting['Team'].isin(teams)].copy()
    pitching = pitching[pitching['Team'].isin(teams)].copy()

    # Step 4: Basic feature engineering
    batting['OBP_plus_SLG'] = batting['OBP'] + batting['SLG']
    pitching['WHIP'] = (pitching['BB'] + pitching['H']) / pitching['IP']

    # Step 5: Merge and add date
    df = pd.merge(batting, pitching, on="Team", suffixes=("_bat", "_pitch"))
    df['Date'] = str(today)

    # Step 6: Save & Upload
    file_name = f"mlb_{today}.csv"
    df.to_csv(file_name, index=False)

    bucket_name = "geto_predict"
    gcs_path = f"inputs/mlb/{file_name}"

    storage_client = storage.Client()
    bucket = storage_client.bucket(bucket_name)
    blob = bucket.blob(gcs_path)
    blob.upload_from_filename(file_name)

    print(f"✅ Uploaded to {bucket_name}/{gcs_path}")

if __name__ == "__main__":
    fetch_today_games_and_stats()
