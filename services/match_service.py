from datetime import datetime


def format_datetime(iso_string: str):
    """
    Преобразует ISO дату в читаемый формат:
    2026-02-12T14:00:00Z → 12.02.2026 14:00 UTC
    """

    if not iso_string:
        return "TBD"

    dt = datetime.fromisoformat(iso_string.replace("Z", "+00:00"))

    return dt.strftime("%d.%m.%Y %H:%M UTC")


def extract_stream_link(match: dict):
    """
    Достаём первую ссылку на стрим (если есть)
    """

    streams = match.get("streams_list") or []

    if not streams:
        return None

    return streams[0].get("raw_url")


def prepare_matches(raw_matches: list):
    """
    Преобразует список матчей API
    в удобную структуру для HTML
    """

    prepared = []

    for match in raw_matches:

        tournament_name = (
            match.get("tournament", {}).get("name") or "Unknown tournament"
        )

        opponents = match.get("opponents") or []

        if len(opponents) == 2:
            team_a = opponents[0].get("opponent", {}).get("name", "TBD")
            team_b = opponents[1].get("opponent", {}).get("name", "TBD")
            teams = f"{team_a} vs {team_b}"
        else:
            teams = "TBD"

        begin_at = format_datetime(match.get("begin_at"))

        status = match.get("status", "unknown")

        stream_link = extract_stream_link(match)

        prepared.append({
            "tournament": tournament_name,
            "teams": teams,
            "begin_at": begin_at,
            "status": status,
            "stream": stream_link
        })

    return prepared
