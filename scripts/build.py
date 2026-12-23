"""Build data/*.csv from archive/slf-fatal-accidents.csv and archive/slf-last-20-years.csv.
    python3 scripts/build.py        (standard library only)

avalanche-deaths.csv: one row per avalanche year (October to September), named by the year it ends.
by-ten-years.csv: the same averaged over ten-year periods counted back from the latest year.
The accident file gives every year it has. A later finished year comes from SLF's table on slf.ch, and only while the two
agree, kind by kind, on every year they share. Accidents in Liechtenstein (canton LI) are left out, as in SLF's older yearly file.
Accidents marked with two kinds from different groups, or none, count as unclear.
Stops if a column or code changes, an accident repeats, a year is missing, the sources disagree or a known total changes.
"""
import collections, csv, json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTROLLED, OPEN = {"building", "transportation.corridor"}, {"tour", "offpiste"}
CODES = {"1": "tour", "2": "offpiste", "3": "transportation.corridor", "4": "building", "": ""}
KNOWN = {1937: 20, 1951: 99, 1970: 56, 1999: 36, 2021: 32}  # SLF's older yearly file, doi 10.16904/14


def stop(msg):
    raise SystemExit(f"build: {msg}")


def year(date):
    y, m = int(date[:4]), int(date[5:7])
    return y + (m >= 10)


def group(kinds):
    s = set(kinds.split(",")) if kinds else set()
    if not s <= CONTROLLED | OPEN:
        stop(f"unknown activity {kinds!r}")
    return "controlled" if s and s <= CONTROLLED else "uncontrolled" if s and s <= OPEN else "unclear"


def write(name, header, rows):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


lines = (ROOT / "archive/slf-fatal-accidents.csv").read_text(encoding="utf-8-sig").splitlines()
start = next((i for i, l in enumerate(lines) if l.startswith("avalanche.id,")), None)
if start is None:
    stop("the accident file's header row is gone")
raw = list(csv.DictReader(lines[start:]))
if len({r["avalanche.id"] for r in raw}) != len(raw):
    stop("an accident is repeated")
deaths, accidents, both = collections.defaultdict(collections.Counter), collections.Counter(), collections.defaultdict(collections.Counter)
for r in raw:
    y, n = year(r["date"]), int(r["number.dead"])
    if r["hydrological.year"] != f"{y - 1}/{y % 100:02d}" or n < 1:
        stop(f"{r['avalanche.id']}: year or deaths don't fit")
    both[y][r["activity"]] += n
    if r["canton"] != "LI":
        deaths[y][r["activity"]] += n
        accidents[y] += 1
last_file = max(deaths)
if sorted(deaths) != list(range(1937, last_file + 1)) or last_file < 2025:
    stop("a year is missing from the accident file")
for y, n in KNOWN.items():
    if sum(deaths[y].values()) != n:
        stop(f"{y}: {sum(deaths[y].values())} deaths, SLF's older yearly file says {n}")

source = {y: "accident file" for y in deaths}
page = next(f for f in json.loads((ROOT / "archive/sources.json").read_text())["files"] if f["name"] == "slf-last-20-years.csv")
table, later, later_accidents = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), collections.Counter()
with open(ROOT / "archive/slf-last-20-years.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        y, kind, n = year(r["date"]), CODES[r["activity_code"]], int(r["killed"])
        table[y][kind] += n
        if r["canton"] != "LI":
            later[y][kind] += n
            later_accidents[y] += 1
if sorted(table) != list(range(page["firstYear"], page["lastYear"] + 1)):
    stop("the slf.ch table doesn't cover the years it says")
for y in table:
    if y <= last_file:
        if table[y] != both[y]:
            stop(f"{y}: slf.ch says {dict(table[y])}, the accident file {dict(both[y])}")
    else:
        deaths[y], accidents[y], source[y] = later[y], later_accidents[y], "slf.ch table"
last = max(deaths)
if sorted(deaths) != list(range(1937, last + 1)):
    stop("a year is missing after the accident file ends")

total = {y: sum(deaths[y].values()) for y in deaths}
groups = {y: collections.Counter() for y in deaths}
for y in deaths:
    for kinds, n in deaths[y].items():
        groups[y][group(kinds)] += n
pair = lambda y, wanted: sum(n for k, n in deaths[y].items() if set(k.split(",")) == wanted)
rows = []
for y in sorted(deaths):
    d = deaths[y]
    rows.append([y, f"{y - 1}-{y % 100:02d}" if y % 100 else f"{y - 1}-{y}", total[y], groups[y]["controlled"], groups[y]["uncontrolled"], groups[y]["unclear"],
                 d["building"], d["transportation.corridor"], pair(y, CONTROLLED), d["tour"], d["offpiste"], pair(y, OPEN),
                 accidents[y], f"{sum(total[z] for z in range(y - 19, y + 1)) / 20:.1f}" if y >= 1956 else "", source[y]])
write("avalanche-deaths.csv", ["year", "winter", "deaths", "deaths_controlled", "deaths_uncontrolled", "deaths_unclear", "buildings",
                               "roads_railways_ski_runs", "buildings_or_roads", "touring", "off_piste", "touring_or_off_piste",
                               "fatal_accidents", "average_deaths_20_years", "source"], rows)

rows = []
periods = (last - 1936) // 10
for i in range(periods):
    b = last - 10 * (periods - 1 - i)
    ys = range(b - 9, b + 1)
    avg = lambda f: f"{sum(f(y) for y in ys) / 10:.1f}"
    rows.append([i + 1, f"{b - 9}–{b}", b - 9, b, avg(total.get), avg(lambda y: groups[y]["controlled"]), avg(lambda y: groups[y]["uncontrolled"]),
                 avg(lambda y: groups[y]["unclear"]), avg(lambda y: deaths[y]["tour"]), avg(lambda y: deaths[y]["offpiste"]),
                 avg(lambda y: pair(y, OPEN))])
write("by-ten-years.csv", ["period_number", "period", "first_year", "last_year", "average_deaths", "average_controlled", "average_uncontrolled",
                           "average_unclear", "average_touring", "average_off_piste", "average_touring_or_off_piste"], rows)
print(f"{len(deaths)} years, 1937 to {last}, {sum(total.values())} deaths; accident file to {last_file}, then slf.ch")
