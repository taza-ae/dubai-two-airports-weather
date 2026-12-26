"""Offline calculations and figures for Taza. Python 3.9+."""
import argparse, csv, gzip, hashlib, io, json
from html import escape
from pathlib import Path
from statistics import mean, median
from collections import defaultdict
import calendar

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--check", action="store_true")
args = parser.parse_args()
months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def save(name, text):
    path = here / name
    if args.check:
        if text.encode() != path.read_bytes():
            raise ValueError("Difference in " + name)
        print("Verified", name)
    else:
        path.write_bytes(text.encode())


def table(name, rows):
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    save(name + ".csv", stream.getvalue())
    if name == "data":
        save("records.json", json.dumps(rows, indent=2, ensure_ascii=False, allow_nan=False) + "\n")


def dot(x, y, radius, color):
    svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" fill="{color}"/>')


def trace(points, color, width=4):
    path = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    svg.append(f'<polyline points="{path}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>')


def share(n, total):
    return round(100*n/total, 2) if total else None

ink, muted, teal, clay, pale = "#132f3a", "#465e68", "#006d68", "#bb461e", "#cbd8d8"
svg = []


def text(x, y, value, size=20, color=ink, anchor="start", weight=400):
    svg.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def rect(x, y, w, h, fill):
    assert w >= 0 and h >= 0 and x >= 0 and x + w <= 1040
    svg.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" fill="{fill}"/>')


def begin(height, tag, title, sub):
    svg.clear()
    svg.extend([f'<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="{height}" viewBox="0 0 1040 {height}" role="img" aria-labelledby="title desc">',
                f'<title id="title">{escape(title)}</title><desc id="desc">{escape(sub)}</desc>',
                '<rect width="100%" height="100%" fill="white"/>',
                '<g font-family="Arial, Helvetica, sans-serif">'])
    text(44, 43, tag, 17, teal, weight=700)
    text(44, 95, title, 37, weight=700)
    text(44, 133, sub, 21, muted)


def finish(height, name="chart"):
    rect(44, height - 57, 952, 1, pale)
    text(44, height - 25, credit, 17, muted)
    text(996, height - 25, "Taza · taza.ae", 19, teal, "end", 700)
    svg.append("</g></svg>")
    save(name + ".svg", "\n".join(svg) + "\n")

credit = "NOAA NCEI GHCNh · Dubai International and Al Maktoum International"
pairs = {}
with gzip.open(here/"inputs/pairs.csv.gz","rt") as stream:
    for r in csv.DictReader(stream):
        stamp = r["dubai_hour"]
        key = (stamp[:10],int(stamp[11:]))
        assert key not in pairs
        pairs[key] = (int(r["dxb_tenths"]),int(r["dwc_tenths"]),int(r["dxb_wind_deg"] or 0),int(r["dwc_wind_deg"] or 0))
from datetime import date, timedelta
dates = [(date(2016,1,1)+timedelta(days=i)).isoformat() for i in range(3653)]
assert len(dates) == 3653
years = range(2016,2026)
def profile(group, hour, period):
    rows = [pairs[d,hour] for d in group if (d,hour) in pairs]
    a,b,wind,other = zip(*rows)
    gap = [x-y for x,y in zip(a,b)]
    result = dict(period=period,hour=hour,possible=len(group),pairs=len(rows),
                  dxb_c=round(mean(a)/10,6),dwc_c=round(mean(b)/10,6),
                  gap_c=round(mean(gap)/10,6),median_gap_c=median(gap)/10,
                  dxb_higher=sum(x>0 for x in gap),equal=gap.count(0),dwc_higher=sum(x<0 for x in gap),
                  dxb_ge30=sum(x>=300 for x in a),dwc_ge30=sum(x>=300 for x in b))
    for tag, values in [("dxb",wind),("dwc",other)]:
        result[tag+"_directions"] = sum(x>0 for x in values)
        result[tag+"_west_north"] = sum(x>=270 for x in values)
    return result

def turn(group, period, early=6, late=14, delta=1):
    eligible = [d for d in group if (d,early) in pairs and (d,late) in pairs]
    def diff(day, h):
        a,b,_,_ = pairs[day,h]
        return a-b
    flags = [diff(d,early)>=delta and diff(d,late)<=-delta for d in eligible]
    return dict(period=period,morning_hour=early,afternoon_hour=late,minimum_gap_c=delta/10,
                paired_days=len(eligible),switches=sum(flags),switch_pct=share(sum(flags),len(eligible)))

groups = [("all",dates)] + [(str(y),[d for d in dates if d.startswith(str(y))]) for y in years]
groups += [(m,[d for d in dates if int(d[5:7])==i]) for i,m in enumerate(months,1)]
groups += [("full_days",[d for d in dates if all((d,h) in pairs for h in range(24))])]
data = [profile(g,h,p) for p,g in groups for h in range(24)]
switches = [turn(g,p,e,l,t) for p,g in groups for e in (5,6,7) for l in (13,14,15) for t in (1,10,20)]
assert sum(r["pairs"] for r in data[:24]) == len(pairs)
assert all(r["dxb_higher"]+r["equal"]+r["dwc_higher"]==r["pairs"] for r in data)
table("data",data)
table("switches",switches)

tag = "DUBAI     /     86,539 PAIRED TEMPERATURES     •     2016–2025"
assert len(pairs)==86539
begin(685,tag,"The warmer airport changes in the afternoon",
      "Mean difference by local hour, Dubai International (DXB) minus Al Maktoum (DWC), in °C.")
for t in range(-1,5):
    y = 476-t*72
    rect(101,y,894,1,pale if t else ink)
    text(84,y+6,str(t),19,muted,"end")
for row in data[:24]:
    h,v = row["hour"],row["gap_c"]
    x = 110+h*37
    rect(x,min(476-v*72,476),27,abs(v*72),teal if v>0 else clay)
    if h%2==0:
        text(x+13,596,f"{h:02d}",18,ink,"middle")
    if h in (4,6,13,18,23):
        text(x+13,round(476-v*72)+(-10 if v>0 else 23),f"{v:+.2f}",18,teal if v>0 else clay,"middle",700)
text(972,232,"DXB warmer",22,teal,"end",700)
text(972,530,"DWC warmer",22,clay,"end",700)
finish(685)
targets = [r for r in switches if r["period"] in months and r["morning_hour"]==6 and r["afternoon_hour"]==14 and r["minimum_gap_c"]==.1]
assert sum(r["switches"] for r in targets)==1994 and sum(r["paired_days"] for r in targets)==3584
begin(700,tag,"September has the most days that switch",
      "Share of paired days with DXB warmer at 06:00 and DWC warmer at 14:00, by month.")
for t in range(0,101,25):
    y = 531-t*3.4
    rect(105,y,892,1,pale)
    text(87,round(y)+6,f"{t}%",18,muted,"end")
for i,row in enumerate(targets):
    x,v = 144+i*74,row["switch_pct"]
    rect(x-25,531-v*3.4,50,v*3.4,clay if i==8 else teal)
    text(x,round(531-v*3.4)-12,f"{v:.1f}%",19,ink,"middle",700)
    text(x,565,months[i],20,ink,"middle")
text(44,615,"The same day must have four readings. Equal temperatures count as no switch.",20,muted)
finish(700,"months")
begin(689,"DUBAI     /     REPORTED WIND DIRECTIONS     •     2016–2025","When does the wind come from the west or north?",
      "Share of valid directions from 270° through 360° inclusive, by local hour.")
for x, name, c in [(44,"Dubai International",teal),(345,"Al Maktoum International",clay)]:
    dot(x+8,179,7,c)
    text(x+26,186,name,21,c,weight=700)
for t in range(0,101,25):
    y=540-3.15*t
    rect(105,y,892,1,pale)
    text(87,round(y)+6,f"{t}%",18,muted,"end")
for airport,color in [("dxb",teal),("dwc",clay)]:
    pts=[(112+i*38,540-315*r[airport+"_west_north"]/r[airport+"_directions"]) for i,r in enumerate(data[:24])]
    trace(pts,color,3)
    for i,(x,y) in enumerate(pts):
        dot(x,y,4.5,color)
        if airport=="dxb" and i%2==0:
            text(x,574,f"{i:02d}",18,ink,"middle")
text(44,611,"Only hours with paired temperatures enter. Direction availability differs by airport.",19,muted)
finish(689,"winds")
