"""Fetch total citations, h-index and i10-index from a Google Scholar profile
and write them to data/scholar.json. Leaves the file untouched on any failure,
so the site keeps showing the last good numbers."""
import datetime, json, os, re, sys, urllib.request

USER = "6WDQQrAAAAAJ"
URL = f"https://scholar.google.com/citations?user={USER}&hl=en"
OUT = os.path.join(os.path.dirname(__file__), "..", "data", "scholar.json")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")

def main():
    req = urllib.request.Request(URL, headers={"User-Agent": UA, "Accept-Language": "en"})
    try:
        html = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")
    except Exception as e:
        print("fetch failed:", e); return 0
    # The stats table: first column after each label is the "All" value.
    vals = re.findall(r'<td class="gsc_rsb_std">(\d+)</td>', html)
    if len(vals) < 6:
        print("stats table not found (probably blocked by Scholar); keeping old numbers")
        return 0
    cit, h, i10 = vals[0], vals[2], vals[4]
    today = datetime.date.today()
    data = {"citations": cit, "h": h, "i10": i10,
            "asof": f"{today.day} {today.strftime('%B %Y')}",
            "updated": today.isoformat()}
    old = {}
    if os.path.exists(OUT):
        with open(OUT) as f: old = json.load(f)
    if all(old.get(k) == data[k] for k in ("citations", "h", "i10")):
        print("numbers unchanged:", cit, h, i10); return 0
    with open(OUT, "w") as f: json.dump(data, f, indent=2); f.write("\n")
    print("updated:", data)
    return 0

if __name__ == "__main__":
    sys.exit(main())
