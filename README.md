<p align="center"><a href="https://taza.ae/research/studies/dubai-two-airports-weather/?utm_source=github&utm_medium=referral&utm_campaign=dubai-two-airports-weather&utm_content=cover"><img src="cover.jpg" alt="Dubai International was warmer at 06:00 and Al Maktoum International warmer at 14:00 on 1,994 of 3,584 days with all four readings in 2016–2025." width="100%"></a></p>

# Which Dubai airport is hotter at dawn and in the afternoon?

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25669655.svg)](https://doi.org/10.5281/zenodo.25669655) &nbsp; **2016–2025** · [Read the study on Taza](https://taza.ae/research/studies/dubai-two-airports-weather/) · [Research library](https://taza.ae/research/studies/)

**[Try the interactive comparison](https://taza.ae/research/desk/dubai-two-airports-weather/explore.html)** · [Hugging Face](https://huggingface.co/datasets/taza-ae/dubai-two-airports-weather) · [Notebook](study.ipynb) · [Source CSV](data.csv) · [Method](METHOD.md) · [العربية](#بالعربية)

**At six in the morning, Dubai International was warmer than Al Maktoum International on 3,470 of 3,611 days with readings at both airports. At two in the afternoon Al Maktoum was usually warmer.** The two sites traded places in that direction on 1,994 of the 3,584 dates when all four temperatures were available.

September made the contrast especially clear. Across ten Septembers, the thermometer at Dubai International averaged 3.23 °C higher at 06:00. By 14:00 it averaged 1.78 °C lower. The reversal happened on **82% of matched September days**, compared with 19% in December.

The two stations offer an unusually detailed picture of how much the time on the clock matters when somebody quotes a temperature for Dubai. Taza matched **86,539 hours** of weather reports at the two airports from 2016 through 2025. The records come from NOAA’s [Global Historical Climatology Network hourly archive](https://www.ncei.noaa.gov/products/global-historical-climatology-network-hourly).

[Compare all 24 hours](data.csv) · [Check other pairs of times](switches.csv) · [Source files](inputs/stations.csv) · [Method and definitions](METHOD.md)

## Which part of the day separates the airports most?

The largest mean gap comes at **04:00**. Dubai International, or DXB, averaged 27.15 °C. Al Maktoum International, or DWC, averaged 23.78 °C. That difference is a little larger than the average gap at midnight and more than three times the largest hourly lead in the other direction.

![Dubai International averages warmer temperatures overnight. Al Maktoum averages warmer readings at noon through 17:00.](chart.svg)

By 11:00 the mean gap had narrowed to a tenth of a degree. At noon it had changed sign. DWC stayed ahead on average through the 17:00 reading. By 18:00 DXB led again. These times locate the changes in the **ten-year averages**. On an individual day the temperatures could cross earlier, later, several times or never.

| Dubai time | Pairs | Mean DXB | Mean DWC | DXB minus DWC | DXB warmer | Ties | DWC warmer |
|---|---:|---:|---:|---:|---:|---:|---:|
| Midnight | 3,615 | 28.86 | 25.76 | +3.10 | 3,545 | 63 | 7 |
| 04:00 | 3,597 | 27.15 | 23.78 | +3.37 | 3,551 | 19 | 27 |
| 06:00 | 3,611 | 26.30 | 23.24 | +3.06 | 3,470 | 118 | 23 |
| 09:00 | 3,624 | 29.11 | 27.96 | +1.14 | 2,392 | 862 | 370 |
| 11:00 | 3,610 | 32.54 | 32.45 | +0.10 | 1,263 | 1,435 | 912 |
| Noon | 3,622 | 33.36 | 33.74 | −0.38 | 857 | 1,389 | 1,376 |
| 13:00 | 3,608 | 33.53 | 34.54 | −1.01 | 904 | 213 | 2,491 |
| 14:00 | 3,619 | 33.34 | 34.33 | −0.99 | 466 | 1,059 | 2,094 |
| 17:00 | 3,601 | 31.90 | 32.03 | −0.13 | 1,053 | 1,377 | 1,171 |
| 18:00 | 3,599 | 31.14 | 30.74 | +0.41 | 1,819 | 1,124 | 656 |
| 22:00 | 3,606 | 29.62 | 27.03 | +2.58 | 3,550 | 22 | 34 |

Temperatures are in °C. Differences use the readings before rounding. A tie means the same reported value. At noon, ties actually outnumbered DWC wins despite DWC having the higher mean.

## How often did the lead change on the same day?

Comparing a set of morning observations with a separate set of afternoon observations leaves a question open. Were the two groups describing the same dates? To answer it we required both airports to report at **both** 06:00 and 14:00. A day qualified only if DXB was strictly warmer at the first reading and DWC strictly warmer at the second. A tie at either hour fell short.

![The morning and afternoon leader switched in the specified direction on 237 of 289 September dates, against 58 of 302 December dates.](months.svg)

| Month | Four readings available | Days with a reversal | Share | Mean 06:00 gap | Mean 14:00 gap |
|---|---:|---:|---:|---:|---:|
| January | 306 | 59 | 19.28% | +3.00 | +0.08 |
| February | 278 | 90 | 32.37% | +2.81 | −0.26 |
| March | 300 | 166 | 55.33% | +2.88 | −0.84 |
| April | 298 | 185 | 62.08% | +3.08 | −1.10 |
| May | 308 | 215 | 69.81% | +2.72 | −1.44 |
| June | 297 | 224 | 75.42% | +2.83 | −1.83 |
| July | 305 | 228 | 74.75% | +2.49 | −1.71 |
| August | 302 | 233 | 77.15% | +2.84 | −1.74 |
| September | 289 | 237 | 82.01% | +3.23 | −1.78 |
| October | 303 | 205 | 67.66% | +3.69 | −1.02 |
| November | 296 | 94 | 31.76% | +3.75 | −0.22 |
| December | 302 | 58 | 19.21% | +3.35 | +0.01 |

The last two columns use every available pair at each individual hour, expressed as DXB minus DWC in °C. **November** had the largest morning gap of any month, yet fewer than one in three complete days saw a reversal. In June the morning gap was smaller, but DWC’s afternoon lead was the largest of the year.

## What if the comparison moves by one hour?

The answer is sensitive to the afternoon reading. Move it to 13:00 and two thirds of dates switch. Move it to 15:00 and just over half do. There is also a measurement issue. Many temperatures in the aviation reports come in whole degrees. At some hours that creates a large number of ties.

| Morning and afternoon | Any positive gap in each direction | At least 1 °C each way | At least 2 °C each way |
|---|---:|---:|---:|
| 05:00 and 13:00 | 67.22% | 43.23% | 21.05% |
| 06:00 and 13:00 | 66.50% | 42.55% | 20.23% |
| 06:00 and 14:00 | 55.64% | 55.64% | 27.04% |
| 06:00 and 15:00 | 51.98% | 51.98% | 23.34% |
| 07:00 and 15:00 | 51.70% | 46.62% | 17.85% |

The first two columns agree exactly at 06:00 and 14:00. Every qualifying date at those two times already had a gap of at least one reported degree in each direction. Require two degrees and **969 days** remain. By that stricter measure the 06:00 and 14:00 pairing yields more reversals than the 06:00 and 13:00 pairing. The largest share of switches and the largest share of pronounced switches can come at different hours.

Restrict the comparison to the 3,182 days with all 24 paired hours and the main figure barely moves, to 55.72%. Another check looks at the 69 dates missing at least one of our four readings. Assign none of them a switch and the share across all 3,653 calendar days is 54.59%. Assign every one a switch and it reaches 56.47%. Those extremes cover missing observations alone.

## When did the temperature reach 30 °C by breakfast?

At 06:00, DXB recorded 30 °C or more on **1,339** matched mornings and DWC on **688**. September contributed 266 at DXB and 72 at DWC. At 14:00 in September the two counts were identical at 294. The difference in how often the sites crossed that line was concentrated early in the day.

The same pattern held in the final year. In 2025, 134 of 357 paired mornings reached 30 °C at DXB against 62 at DWC. The afternoon totals were 255 and 262. The six o’clock observation cannot establish whether the entire night stayed above the line.

## Which way was the wind blowing?

The archive also records the direction the wind came from. We counted directions in the quadrant running clockwise from due west to due north. At DXB that quadrant accounted for **163 of 3,305** usable readings at 06:00, about 5%. At 15:00 it supplied **3,129 of 3,527**, nearly 89%. DWC moved from 3.4% to 85.2% across those hours.

![The share of usable directions from 270 through 360 degrees rises sharply near midday at both stations.](winds.svg)

The daily wind pattern gives useful context for the afternoon change. The curves pool all seasons and have different denominators because either airport can lack a usable direction. They cannot establish how much of the temperature contrast comes from wind, the surrounding ground, local development or other differences between sites.

## What can these stations tell us about the city?

The comparison follows two fixed weather stations at 10.4 and 18.9 metres above sea level. It describes outdoor air at the airport sites. It cannot rank neighbourhoods, estimate how hot a pavement feels or isolate an urban heat effect. Reports at half past the hour stay out throughout, so changes in reporting frequency cannot give one day twice the weight.

For a figure about a particular trip or time of day, keep the station name and the Dubai clock hour beside the temperature. Both are necessary to interpret a city where the average difference changes sign twice a day.

## بالعربية

<p dir="rtl" lang="ar">بين عامي ٢٠١٦ و٢٠٢٥ كان مطار دبي الدولي أدفأ من مطار آل مكتوم الدولي عند السادسة صباحاً في ٣٬٤٧٠ يوماً من أصل ٣٬٦١١ يوماً توافرت فيها قراءات للمطارين. وبلغ متوسط الفارق ٣٫٠٦ درجات مئوية صباحاً، بينما كان مطار آل مكتوم أدفأ بنحو درجة مئوية واحدة عند الثانية ظهراً.</p>

<p dir="rtl" lang="ar">وفي ١٬٩٩٤ يوماً من أصل ٣٬٥٨٤ يوماً توافرت فيها القراءات الأربع، كان مطار دبي الدولي أدفأ صباحاً ومطار آل مكتوم أدفأ بعد الظهر. وبلغت نسبة هذه الأيام ٨٢٪ في سبتمبر و١٩٪ في ديسمبر. تقتصر المقارنة على محطتي الرصد ولا تحدّد سبب اختلاف الحرارة أو درجة الحرارة في كل حي.</p>

## What is in this release

Which airport was warmer at your chosen hour? [Open the tool](https://taza-ae-dubai-data-desk.static.hf.space/dubai-two-airports-weather/explore.html) to change the inputs, download the selected rows or share the comparison. The [complete kit](https://taza-ae-dubai-data-desk.static.hf.space/dubai-two-airports-weather/dubai-two-airports-weather.zip) includes an offline copy in `explore.html`.

**Main table · 576 rows** · [CSV](data.csv) · [JSON](records.json) · [Parquet](data.parquet) · [Field definitions](DATA-DICTIONARY.md) · [Schema](datapackage.json)

- [switches.csv](switches.csv) · 648 rows

### Reproduce the analysis

Run `python3 build.py --check` from the extracted folder. [METHOD.md](METHOD.md) describes the inputs, requirements and checks. The [notebook](study.ipynb) works with the local tables. Run `python3 notebook.py` for the same calculation in a terminal.

### Charts and syndication

[High-resolution PNG](chart.png) · Editable SVGs · [Chart](chart.svg) · [Months](months.svg) · [Winds](winds.svg)

[Download the story metadata](story.json) for the key result, scope, limitations and attribution. Use the following HTML to publish a chart with a credit and a link to the interactive version.

```html
<iframe title="Which Dubai airport is hotter at dawn and in the afternoon?" src="https://taza.ae/research/desk/dubai-two-airports-weather/embed.html" width="100%" height="720" loading="lazy" referrerpolicy="no-referrer" style="border:0"></iframe>
<p>Source · <a href="https://taza.ae/research/studies/dubai-two-airports-weather/">Taza Research (taza.ae)</a> · Which Dubai airport is hotter at dawn and in the afternoon?<br>Data from NOAA NCEI GHCNh.</p>
```

> [Taza Research (taza.ae)](https://taza.ae/research/studies/dubai-two-airports-weather/), “Which Dubai airport is hotter at dawn and in the afternoon?” v1.0.0. Data from NOAA NCEI GHCNh. https://doi.org/10.5281/zenodo.25669655

[Data and artwork terms](NOTICE.md) · [Software licence](LICENSE) · [Citation](CITATION.cff) · [File checksums](SHA256SUMS)

### Related Taza studies

- [Which UK airports sent flights to Dubai on time?](https://github.com/taza-ae/uk-to-dubai-flight-delays)
- [How much warmer is the sea off Dubai in autumn at similar air temperatures?](https://github.com/taza-ae/dubai-sea-and-air-temperature)
- [Taza Data Desk · all studies and downloads](https://taza-ae-dubai-data-desk.static.hf.space/)
