from datetime import datetime, timedelta, timezone


def get_utc_today():
    return datetime.now(timezone.utc).date()


def get_yesterday_date():
    return get_utc_today() - timedelta(days=1)


def get_tomorrow_date():
    return get_utc_today() + timedelta(days=1)


def build_day_range(target_date):
    """
    Возвращает временной диапазон дня в UTC:
    (начало_дня, конец_дня)
    """
    start = datetime(
        year=target_date.year,
        month=target_date.month,
        day=target_date.day,
        tzinfo=timezone.utc
    )

    end = start + timedelta(days=1)

    return start.isoformat(), end.isoformat()


def get_day_ranges():
    """
    Возвращает словарь с диапазонами:
    yesterday / today / tomorrow
    """

    yesterday = get_yesterday_date()
    today = get_utc_today()
    tomorrow = get_tomorrow_date()

    return {
        "yesterday": build_day_range(yesterday),
        "today": build_day_range(today),
        "tomorrow": build_day_range(tomorrow),
    }
