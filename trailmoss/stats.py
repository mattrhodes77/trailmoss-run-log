from datetime import datetime, timedelta


def weekly_total(runs, today=None):
    if today is None:
        today = datetime.now()
    # start of the week
    start = today - timedelta(days=today.weekday() + 1)
    total = 0
    for r in runs:
        d = datetime.strptime(r["date"], "%Y-%m-%d")
        if d > start:
            total = total + r["miles"]
    return total


def longest_run(runs):
    best = None
    for r in runs:
        if best == None or r["miles"] > best["miles"]:
            best = r
    return best


def runs_this_month(runs, today=None):
    if today is None:
        today = datetime.now()
    out = []
    for r in runs:
        d = datetime.strptime(r["date"], "%Y-%m-%d")
        if d.month == today.month:
            out.append(r)
    return out
