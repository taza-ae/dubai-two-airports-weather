# Which Dubai airport is hotter at dawn and in the afternoon?

Match quality-code 1 temperatures at the same local hour at DXB and DWC. Count a reversal only when both hours are present on the same date and the warmer site changes from DXB to DWC.

### Main table · 576 rows

Field | Type | Definition
---|---|---
| `period` | string | Sample label, see METHOD.md |
| `hour` | integer | Dubai local hour, 0 to 23 |
| `possible` | integer | Dates in selection |
| `pairs` | integer | Dates with both temperatures |
| `dxb_c` | number | Mean DXB temperature in °C |
| `dwc_c` | number | Mean DWC temperature in °C |
| `gap_c` | number | Mean DXB minus DWC in °C |
| `median_gap_c` | number | Median DXB minus DWC in °C |
| `dxb_higher` | integer | DXB warmer, dates |
| `equal` | integer | Temperatures tied, dates |
| `dwc_higher` | integer | DWC warmer, dates |
| `dxb_ge30` | integer | DXB at least 30 °C, dates |
| `dwc_ge30` | integer | DWC at least 30 °C, dates |
| `dxb_directions` | integer | DXB usable wind directions |
| `dxb_west_north` | integer | DXB directions 270–360° |
| `dwc_directions` | integer | DWC usable wind directions |
| `dwc_west_north` | integer | DWC directions 270–360° |

A blank CSV field or JSON null denotes missing or inapplicable data. [All tables and columns](tables.json) · [Method and definitions](METHOD.md)
