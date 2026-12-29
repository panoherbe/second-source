"""Case 1: did 139 regional rises in odlscan 0.1 really happen "without rain at the gauge"?

Second source: the hourly rain record of the German weather service (DWD Open Data), read directly, without odlscan's
code. For each event the script takes the nearest gauge within 20 km that has a reading between two hours before the
event and one hour after it. "Rain": at least 0.1 mm in one of these hours. "No rain": a reading for every one of these
hours, all below 0.1 mm. "Incomplete": some hours have no reading and the others are dry.
Also read: odlscan's published event list (GitHub) and the station list of the radiation network (BfS).
Needs Python 3.10 or newer, no packages; about a minute, about 100 small files. With a file name as argument the
result for every event is written as CSV, with the readings used: python3 check.py result.csv
"""
import csv
import io
import json
import math
import re
import sys
import time
import urllib.error
import urllib.request
import zipfile
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta

EVENTS = "https://raw.githubusercontent.com/panoherbe/odlscan/722e863/nachweis/2026-11-02/ereignisse_stunden.csv"
SITES = ("https://www.imis.bfs.de/ogc/opendata/ows?service=WFS&version=1.1.0&request=GetFeature"
         "&typeName=opendata:odlinfo_sitelist&outputFormat=application/json")
DWD = "https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/precipitation/recent/"
MAX_KM, RAIN_MM = 20.0, 0.1


def get(url):
    request = urllib.request.Request(url, headers={"User-Agent": "second-source-case-1/0.1"})
    for attempt in range(3):  # a server may be slow for a moment
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return answer.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == 2:
                raise
            time.sleep(3)


def km(lat1, lon1, lat2, lon2):
    a, b = math.radians(lat1), math.radians(lat2)
    h = math.sin((b - a) / 2) ** 2 + math.cos(a) * math.cos(b) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 12742 * math.asin(math.sqrt(h))


def rain(file):
    """Hour (UTC) -> mm; missing values (-999) are left out."""
    with zipfile.ZipFile(io.BytesIO(get(DWD + file))) as z:
        text = z.read(next(n for n in z.namelist() if n.startswith("produkt_"))).decode("latin-1")
    lines = [[c.strip() for c in line.split(";")] for line in text.splitlines() if line.strip()]
    t, r = lines[0].index("MESS_DATUM"), lines[0].index("R1")
    return {x[t]: float(x[r]) for x in lines[1:] if float(x[r]) > -999}


events = [e for e in csv.DictReader(io.StringIO(get(EVENTS).decode("utf-8-sig")), delimiter=";")
          if e["art"] == "oben" and e["klasse"] == "regional"]
place = {}
for f in json.loads(get(SITES))["features"]:
    lon, lat = f["geometry"]["coordinates"][:2]
    place[f["properties"]["kenn"]] = (lat, lon)
files = {int(n[16:21]): n for n in re.findall(r"stundenwerte_RR_\d{5}_akt\.zip", get(DWD).decode("latin-1"))}
stations = []
for line in get(DWD + "RR_Stundenwerte_Beschreibung_Stationen.txt").decode("latin-1").splitlines()[2:]:
    c = line.split()
    if len(c) > 6 and c[0].isdigit() and int(c[0]) in files:
        stations.append((int(c[0]), float(c[4]), float(c[5])))

events = [dict(e, result="no reading within 20 km", gauge="", km="", mm="") for e in events]
for e in events:
    first = datetime.strptime(e["von_utc"], "%Y-%m-%dT%H") - timedelta(hours=2)
    last = datetime.strptime(e["bis_utc"], "%Y-%m-%dT%H") + timedelta(hours=1)
    e["hours"] = [(first + timedelta(hours=k)).strftime("%Y%m%d%H")
                  for k in range(int((last - first).total_seconds() // 3600) + 1)]
    here = place.get(e["kenn"])  # one probe is no longer in the station list
    near = sorted((km(*here, lat, lon), i) for i, lat, lon in stations) if here else []
    e["near"] = [(d, i) for d, i in near if d <= MAX_KM]

record, open_events, step = {}, [e for e in events if e["near"]], 0
while open_events:  # first the nearest gauge for every event, then the next one where there was no reading
    needed = sorted({e["near"][step][1] for e in open_events} - set(record))
    with ThreadPoolExecutor(4) as pool:
        record.update(zip(needed, pool.map(lambda i: rain(files[i]), needed)))
    for e in open_events:
        distance, i = e["near"][step]
        values = [record[i][h] for h in e["hours"] if h in record[i]]
        if values:
            dry = "no rain" if len(values) == len(e["hours"]) else "incomplete"
            e.update(result="rain" if max(values) >= RAIN_MM else dry, gauge=i, km=f"{distance:.1f}",
                     mm=" ".join(str(record[i].get(h, "-")) for h in e["hours"]))
    step += 1
    open_events = [e for e in open_events if not e["gauge"] and len(e["near"]) > step]

count = Counter((e["result"], e["regenmesser"]) for e in events)
print(f"Claim: {len(events)} regional rises without rain at the gauge")
print(f"Second source: {len(record)} gauges of the weather service, read directly")
for result in ("rain", "no rain", "incomplete", "no reading within 20 km"):
    print(f"  {result:24}{count[result, '1'] + count[result, '0']:4}"
          f"   (odlscan had gauge data for {count[result, '1']}, none for {count[result, '0']})")
kinds = {e["result"] for e in events}
print("Result:", "disagreement, ask a person" if "rain" in kinds
      else "agreement" if kinds == {"no rain"} else "open, readings are missing, ask a person")
if len(sys.argv) > 1:
    with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
        table = csv.writer(f)
        table.writerow(["probe", "name", "from_utc", "to_utc", "gauge_data_in_odlscan", "weather_service", "gauge", "km", "mm_per_hour"])
        table.writerows([e["kenn"], e["name"], e["von_utc"], e["bis_utc"], "yes" if e["regenmesser"] == "1" else "no",
                         e["result"], e["gauge"], e["km"], e["mm"]] for e in events)
