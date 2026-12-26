import os
import requests

from datetime import datetime
from zoneinfo import ZoneInfo
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("CRICKET_API_KEY")

BASE_URL = "https://api.cricapi.com/v1"


def get_live_matches():

    if not API_KEY:
        raise ValueError("Cricket API key is missing")

    url = f"{BASE_URL}/currentMatches"

    params = {
        "apikey": API_KEY,
        "offset": 0
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    result = response.json()

    if result.get("status") != "success":
        raise Exception(
            result.get("reason", "Cricket API failed")
        )

    matches = result.get("data", [])

    today = datetime.now(
        ZoneInfo("Asia/Kolkata")
    ).date().isoformat()

    live_matches = []

    completed_words = [
        "won by",
        "match tied",
        "match drawn",
        "no result",
        "abandoned",
        "cancelled"
    ]

    for match in matches:

        match_status = str(
            match.get("match_status", "")
        ).lower()

        api_status = str(
            match.get("status", "")
        ).lower()

        match_date = str(
            match.get("date", "")
        )

        if api_status != "live":
            continue

        if any(
            word in match_status
            for word in completed_words
        ):
            continue

        if match_date != today:
            continue

        live_matches.append(match)

    return live_matches


def get_upcoming_matches():

    if not API_KEY:
        raise ValueError("Cricket API key is missing")

    url = f"{BASE_URL}/matches"

    params = {
        "apikey": API_KEY,
        "offset": 0
    }

    response = requests.get(
        url,
        params=params,
        timeout=20
    )

    response.raise_for_status()

    result = response.json()

    if result.get("status") != "success":
        raise Exception(
            result.get("reason", "Cricket API request failed")
        )

    return result.get("data", [])