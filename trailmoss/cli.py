import sys
from datetime import datetime

from tabulate import tabulate

from trailmoss import stats, storage


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        print("usage: trailmoss add|week|longest|month")
        return
    cmd = args[0]
    runs = storage.load_runs()
    if cmd == "add":
        date = args[1]
        datetime.strptime(date, "%Y-%m-%d")
        miles = float(args[2])
        note = args[3] if len(args) > 3 else ""
        runs.append({"date": date, "miles": miles, "note": note})
        storage.save_runs(runs)
        print("added")
    elif cmd == "week":
        print("This week: " + str(stats.weekly_total(runs)) + " miles")
    elif cmd == "longest":
        r = stats.longest_run(runs)
        print("Longest: " + str(r["miles"]) + " miles on " + r["date"])
    elif cmd == "month":
        rows = []
        for r in stats.runs_this_month(runs):
            d = datetime.strptime(r["date"], "%Y-%m-%d")
            rows.append([d.strftime("%a %d %b"), r["miles"], r["note"]])
        print(tabulate(rows, headers=["Day", "Miles", "Note"]))
    else:
        print("unknown command " + cmd)
