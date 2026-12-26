
from cricket_service import get_live_matches

try:

    matches = get_live_matches()

    print("\n========== LIVE CRICKET MATCHES ==========\n")

    if not matches:
        print("No live matches available right now.")

    for match in matches:

        print("Match:", match.get("name"))
        print("Status:", match.get("status"))
        print("Teams:", match.get("teams"))
        print("----------------------------------------")

except Exception as error:

    print("API ERROR:", error)
