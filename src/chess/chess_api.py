import requests

CHESS_API_BASE = "https://api.chess.com/pub"

HEADERS = {
    "accept": "application/json",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Python/3.10 requests/2.31.0"
}


def get_player_profile(username: str):
    """
    Fetch the profile information of a Chess.com player.
    Returns a dict with player data.
    Raises requests.exceptions.HTTPError on failure.
    """
    url = f"{CHESS_API_BASE}/player/{username}"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.json()


def get_player_stats(username: str):
    """
    Fetch the stats of a Chess.com player.
    Returns a dict with stats data.
    Raises requests.exceptions.HTTPError on failure.
    """
    url = f"{CHESS_API_BASE}/player/{username}/stats"
    response = requests.get(url, headers=HEADERS)
    response.raise_for_status()
    return response.json()
