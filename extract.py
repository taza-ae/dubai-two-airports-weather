"""Optional. Reconstruct the paired readings from local or downloaded NOAA station files."""
import argparse, csv, gzip, hashlib, io
from pathlib import Path
from urllib.request import urlopen
from datetime import datetime, timedelta

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('cache', type=Path, help='Directory for NOAA station files')
args = parser.parse_args()
args.cache.mkdir(parents=True, exist_ok=True)
folder = here / 'inputs'
sources = io.StringIO()
writer = csv.writer(sources, lineterminator='\n')
writer.writerow(['file', 'url', 'sha256'])
stations = []
for label, code in [('dxb', 'AEI0000OMDB'), ('dwc', 'AEI0000OMDW')]:
    values = {}
    for year in range(2015, 2026):
        name = f'{label}{year}.psv'
        path = args.cache / name
        url = f'https://www.ncei.noaa.gov/oa/global-historical-climatology-network/hourly/access/by-year/{year}/psv/GHCNh_{code}_{year}.psv'
        if not path.exists():
            with urlopen(url, timeout=120) as resp:
                path.write_bytes(resp.read())
        writer.writerow([name, url, hashlib.sha256(path.read_bytes()).hexdigest()])
        with path.open(encoding='utf-8') as file:
            for r in csv.DictReader(file, delimiter='|'):
                assert r['STATION'] == code
                if r['Minute'] != '00' or r['temperature_Quality_Code'] != '1' or not r['temperature']:
                    continue
                d = datetime.fromisoformat(r['DATE']) + timedelta(hours=4)
                if d.second or not 2016 <= d.year <= 2025:
                    continue
                assert d not in values
                temp = round(float(r['temperature'])*10)
                wind = int(r['wind_direction']) if r['wind_direction_Quality_Code'] == '1' and r['wind_direction'] else 0
                values[d] = (temp, wind if 1 <= wind <= 360 else '')
    stations.append(values)

pairs = io.StringIO()
w = csv.writer(pairs, lineterminator='\n')
w.writerow(['dubai_hour','dxb_tenths','dwc_tenths','dxb_wind_deg','dwc_wind_deg'])
a, b = stations
for d in sorted(a.keys() & b.keys()):
    w.writerow([d.isoformat(timespec='hours'), a[d][0], b[d][0], a[d][1], b[d][1]])
(folder / 'stations.csv').write_text(sources.getvalue(), encoding='utf-8')
with (folder / 'pairs.csv.gz').open('wb') as dest, gzip.GzipFile(filename='', fileobj=dest, mode='wb', mtime=0) as gz:
    gz.write(pairs.getvalue().encode())
