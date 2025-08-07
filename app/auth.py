from datetime import timedelta, date

def generate_dates(start: date, end: date, parts: int):
    delta_days = (end - start).days + 1
    interval = max(1, delta_days // parts)
    return [start + timedelta(days=i * interval) for i in range(parts)]
    