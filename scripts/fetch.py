"""Download SLF's records of fatal avalanche accidents in Switzerland.
    python3 scripts/fetch.py          the table on slf.ch, which holds every new year (this is what the schedule runs)
    python3 scripts/fetch.py --all    also the long accident file on EnviDat; run by hand, because EnviDat's robots.txt
                                      asks automated programs to stay off its dataset pages
Standard library only. Writes archive/slf-last-20-years.csv (date, canton, activity code and deaths),
archive/slf-fatal-accidents.csv (as downloaded, with --all) and archive/sources.json (URL, bytes, sha256, date).
"""
import csv, datetime, hashlib, html, json, pathlib, re, sys, time, urllib.error, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
API = "https://www.envidat.ch/api/3/action/package_show?id=fatal-avalanche-accidents-in-switzerland-since-1936-37"
PAGE = "https://www.slf.ch/en/avalanches/avalanches-and-avalanche-accidents/avalanche-accidents-of-the-past-20-years/"


def stop(msg):
    raise SystemExit(f"fetch: {msg}")


def get(url):
    for attempt in range(1, 5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=60) as r:
                body = r.read()
            time.sleep(3)  # EnviDat asks for three seconds between requests
            return body
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404):
                stop(f"{url}: {e}")
            err = e
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            err = e
        time.sleep(10 * attempt)
    stop(f"{url}: {err}")


today = datetime.date.today().isoformat()
entry = lambda name, url, body, **more: {"name": name, "url": url, "retrieved": today, "bytes": len(body),
                                         "sha256": hashlib.sha256(body).hexdigest(), **more}
if "--all" in sys.argv:
    package = json.loads(get(API))["result"]
    if package["license_id"] != "cc-by":
        stop(f"the licence on EnviDat is now {package['license_id']}")
    newest = max((r for r in package["resources"] if r["format"].upper() == "CSV"), key=lambda r: r["last_modified"] or "")
    accidents = get(newest["url"])
    if not accidents.decode("utf-8-sig").startswith("WSL Institute for Snow and Avalanche Research SLF"):
        stop(f"not the file expected; it starts {accidents[:120]!r}")
    (ARCHIVE / "slf-fatal-accidents.csv").write_bytes(accidents)
    long_file = entry("slf-fatal-accidents.csv", newest["url"], accidents, doi="10.16904/envidat.412", licence="CC BY 4.0")
else:
    long_file = next(f for f in json.loads((ARCHIVE / "sources.json").read_text())["files"] if f["name"] == "slf-fatal-accidents.csv")

page = get(PAGE)
text = page.decode("utf-8")
until = re.search(r"\(1 October (\d{4}) - 30 September (\d{4})\)", text)
if not until:
    stop("the years covered are no longer stated on the slf.ch page")
clean = lambda s: html.unescape(re.sub(r"<[^>]+>", " ", s)).strip()
table = [[clean(c) for c in re.findall(r"(?s)<t[dh][^>]*>(.*?)</t[dh]>", tr)] for tr in re.findall(r"(?s)<tr.*?</tr>", text)]
if table[0] != ["Date", "Canton", "Location", "Elevation", "Aspect", "Activity", "Dang.lev.", "caught", "buries", "killed"]:
    stop(f"the slf.ch table's columns changed: {table[0]}")

with open(ARCHIVE / "slf-last-20-years.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "canton", "activity_code", "killed"])
    w.writerows([r[0], r[1], r[5], r[9]] for r in table[1:])
meta = {"retrieved": today, "userAgent": UA, "files": [
    long_file,
    entry("slf-last-20-years.csv", PAGE, page, note="date, canton, activity code and deaths taken from the page; size and hash are the page's",
          firstYear=int(until[1]) + 1, lastYear=int(until[2]))]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
print(f"accident file of {long_file.get('retrieved', 'earlier')}; slf.ch table {until[1]}-{until[2]}, {len(table) - 1} accidents")
