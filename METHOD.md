# Two thermometers on one clock

## Source and audit trail

Taza used the [Global Historical Climatology Network hourly archive](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly) at NOAA National Centers for Environmental Information. Cite Menne et al. (2023), [GHCNh](https://doi.org/10.25921/jp3d-3v19), Dubai International and Al Maktoum International, 2016–2025 local dates. The archive includes different types of weather reports, including aviation and synoptic observations.

| Station | ID | Latitude | Longitude | Elevation in station file |
|---|---|---:|---:|---:|
| Dubai International, DXB | AEI0000OMDB | 25.2550° N | 55.3643° E | 10.4 m |
| Al Maktoum International, DWC | AEI0000OMDW | 24.8861° N | 55.1722° E | 18.9 m |

The 22 station-year URLs and SHA-256 digests are in [inputs/stations.csv](inputs/stations.csv). The 2015 UTC files supply the first four Dubai hours of 2016. The bundled [paired extract](inputs/pairs.csv.gz) contains only matched observations. Fields are the Dubai timestamp to the hour, DXB and DWC air temperatures in integer tenths of a degree Celsius and wind directions in degrees at each site. Missing direction is blank. Taza’s CC BY 4.0 grant covers its original work. Credit NOAA NCEI for the observations.

## Processing

1. Retain reports at minute and second zero. Convert to Dubai time (UTC+4) and keep 1 January 2016 through 31 December 2025. Require the literal NOAA temperature quality code `1` at each site and a reported temperature. This is a conservative subset. Reports with other flags may be usable for other studies. Stop on duplicate local timestamps.
2. Join by local timestamp, leaving 86,539 pairs of 87,672 possible. Do not interpolate. Each clock hour can contribute at most once per date. The paired means describe different sets of dates at different hours. Report precision varies. In particular many aviation temperatures are whole degrees.
3. For wind retain numerical directions from 1 through 360 with their own quality code `1` on those same temperature pairs. Exclude blanks, zero and codes outside this range. Count bearings from 270 to 360 inclusive, clockwise from west through north. Divide separately by the number of retained directions at each site. The result is a sector frequency, independent of the speed.
4. For each pair of times on the same date, count DXB warmer first and DWC warmer later. Require the stated positive difference at both times. A tie or the reverse sequence fails. The minimum positive increment here is 0.1 °C. Restrict each denominator to dates with both stations at both times.

## Files and units

[data.csv](data.csv) and [records.json](records.json) contain 576 rows. Each of 24 overlapping samples has 24 rows. The label `period` is all dates, a single year, a calendar month pooled across years, or `full_days` for dates with 24 paired readings. Never sum the samples.

| Fields | Meaning |
|---|---|
| hour, possible, pairs | Local hour 0–23, dates in the selection, dates with paired readings at that hour |
| dxb_c, dwc_c | Paired mean air temperature in °C at each airport |
| gap_c, median_gap_c | Mean and median of DXB minus DWC in °C |
| dxb_higher, equal, dwc_higher | Counts of dates, summing to pairs |
| dxb_ge30, dwc_ge30 | Counts of dates reaching 30 °C at this time |
| dxb_directions, dwc_directions | Directions meeting the additional filter |
| dxb_west_north, dwc_west_north | Counts in the inclusive 270–360° sector |

[switches.csv](switches.csv) has 648 rows. Each sample has nine combinations of morning and afternoon hours and three minimum differences in °C. `paired_days` is the four-reading denominator, `switches` the qualifying count and `switch_pct` their ratio times 100. These checks overlap. Mean gaps use the unrounded observations and can differ slightly from a subtraction of two printed means.

## Run locally

Python 3.9 or later, standard library only. From the repository root run `python3 build.py --check` for an offline byte comparison of every derived table and graphic. Omit the flag to rewrite those files. [notebook.py](notebook.py) recalculates three comparisons directly from the compressed observations.

To recreate the extract, run `python3 extract.py /path/to/cache` in a copy of the repository. This downloads missing source files and rewrites both input files. Compare the resulting manifest with the original first. NOAA can revise historical observations. Compression can also vary between software versions. The matched readings cannot separate changes in observing practice, local development, weather or site exposure.
