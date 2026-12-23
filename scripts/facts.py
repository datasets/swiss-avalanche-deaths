"""Print the exact values behind the README, charts and promotion claims.    python3 scripts/facts.py"""
import csv, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
load = lambda n: [{k: (float(v) if "." in v else int(v)) if v.replace(".", "", 1).isdigit() else v for k, v in r.items()} for r in csv.DictReader(open(D / n, encoding="utf-8"))]
w = {r["year"]: r for r in load("avalanche-deaths.csv")}
last = max(w)
T, S, O, U = ({y: w[y][c] for y in w} for c in ("deaths", "deaths_controlled", "deaths_uncontrolled", "deaths_unclear"))


def span(a, b):
    ys = range(a, b + 1)
    t, s, o, u = (sum(x[y] for y in ys) for x in (T, S, O, U))
    return f"{a}-{b}: {t} deaths, {t / len(ys):.1f} a year; controlled {s} ({100 * s / t:.1f}%, {s / len(ys):.2f} a year), uncontrolled {o} ({100 * o / t:.1f}%, {o / len(ys):.1f} a year), unclear {u}"


top = lambda x, n=5, up=False: sorted(((v, y) for y, v in x.items()), reverse=not up)[:n]
print("All,", span(1937, last))
print("First 40 years,", span(1937, 1976))
print("Last 20 years,", span(last - 19, last))
print("1951:", w[1951])
print("1999:", w[1999])
print("Latest:", w[last], "| from 10 years:", span(last - 9, last))
print("Most deaths:", top(T), "| fewest:", top(T, 5, True))
print("Controlled, most:", top(S), "| uncontrolled, most:", top(O, 7))
print("Last 20 years with a death in controlled areas:", {y: S[y] for y in range(last - 19, last + 1) if S[y]})
print("Last year controlled areas reached 10:", max(y for y in S if S[y] >= 10), "| 5:", max(y for y in S if S[y] >= 5))
print("Last year with a death recorded in a building:", max(y for y in w if w[y]["buildings"] + w[y]["buildings_or_roads"]))
print("Years without any death:", [y for y in T if not T[y]])
a20 = {y: w[y]["average_deaths_20_years"] for y in w if w[y]["average_deaths_20_years"] != ""}
print("20-year average, highest:", top(a20, 2), "lowest:", top(a20, 2, True), "latest:", a20[last])
print("Touring or off-piste, both marked:", sum(r["touring_or_off_piste"] for r in w.values()), "| building or road, both marked:", sum(r["buildings_or_roads"] for r in w.values()))
for r in load("by-ten-years.csv"):
    print(*(f"{k.replace('average_', '')} {v}" if k.startswith("average") else v for k, v in r.items() if k in ("period",) or k.startswith("average")), sep=" | ")
A = pathlib.Path(__file__).resolve().parent.parent / "archive"
raw = list(csv.DictReader((A / "slf-fatal-accidents.csv").read_text(encoding="utf-8-sig").splitlines()[3:]))
print("Deadliest single avalanches:", [(r["date"], r["canton"], r["number.dead"], r["activity"]) for r in sorted(raw, key=lambda r: -int(r["number.dead"]))[:3]])
print("Last recorded in or around a building:", max(r["date"] for r in raw if "building" in r["activity"]))
li = [r for r in raw if r["canton"] == "LI"]
print("Liechtenstein, left out:", len(li), "accidents,", sum(int(r["number.dead"]) for r in li), "deaths")
clear = ({"building", "transportation.corridor"}, {"tour", "offpiste"})
print("Unclear:", [(r["date"], r["number.dead"], r["activity"]) for r in raw if not r["activity"] or not any(set(r["activity"].split(",")) <= c for c in clear)])
