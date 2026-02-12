import requests
from config import API_TOKEN, BASE_URL


HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}"
}


def get_matches_by_range(start_iso: str, end_iso: str):
    """
    Получает матчи за указанный диапазон времени (UTC).
    """

    url = f"{BASE_URL}/matches"

    params = {
        "range[begin_at]": f"{start_iso},{end_iso}",
        "sort": "begin_at",
        "per_page": 100
    }

    response = requests.get(url, headers=HEADERS, params=params)

    if response.status_code != 200:
        print("Ошибка API:", response.status_code, response.text)
        return []

    return response.json()
