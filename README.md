# Wheeler Workload & Fatigue Study — From "What Happened" to "What It Might Mean"

**Phase 2 of the Wheeler case study: does his arm angle redesign also
imply a change in estimated elbow load? And is there a detectable
within-season fatigue signature across six years of pitch-level data?**

Part of the [Emerson Performance](https://github.com/ejimenezperformance)
analytics portfolio (EP-TSP framework). Extends
[wheeler-dri-case-study](https://github.com/ejimenezperformance/wheeler-dri-case-study)
(which established the mechanical redesign and its performance
implications) toward injury-risk and fatigue questions, using the same
underlying pitch-level dataset.

*[Versión en español disponible aquí](README.es.md)*

---

## The question

`wheeler-dri-case-study` established that Wheeler's arm angle drop
(38.8° → 22.1°, four-seam) was a controlled redesign, not decline — his
release consistency held and his velocity didn't collapse. This project
asks two follow-up questions that shift from descriptive to predictive:
does that redesign carry implications for elbow load (informed by
biomechanics literature), and is there any evidence of fatigue
accumulating within a season that this framework should account for?

## Finding 1 — The redesign lowered estimated elbow load, not just angle

![Torque proxy trend](outputs/torque_proxy_trend_EN.png)

| Season | Arm Angle | Pitch Volume | Est. Torque Change (Nm, vs. 2020) |
|---|---|---|---|
| 2020 | 37.9° | 1,239 | 0.0 (baseline) |
| 2022 | 34.8° | 2,846 | -1.3 |
| 2024 | 24.6° | 3,450 | -5.6 |
| 2026 | 22.2° | 1,614 | -6.6 |

Using a literature-based proxy (Driveline Baseball, 2026: elbow varus
torque increases approximately 4.23 Nm per 10° of arm angle rise), Wheeler's
mechanical redesign is associated with an estimated **6.6 Nm reduction**
in elbow varus torque from 2020 to 2026 — alongside sustained performance
(established in the original case study). This reframes the original
finding: the redesign wasn't just performance-neutral, it may have been
risk-reducing, based on this specific literature relationship. **This is
a proxy calculation, not a direct biomechanical measurement** — see
Limitations.

## Finding 2 — No consistent within-season fatigue signature

![Within-season fatigue](outputs/within_season_fatigue_EN.png)

Monthly velocity, expressed as a deviation from each season's own
average, shows no repeating late-season decline pattern across six
years. Some seasons (2022, 2024) show velocity *increasing* into
September/October; others (2020, 2025) show mid-season dips that don't
persist. There is no evidence in this dataset of a systematic fatigue
signature tied to calendar time within a season for this pitcher.

## Why this matters

Together, these findings refine — but don't contradict — the original
case study's conclusion. The mechanical redesign appears to have reduced
estimated elbow stress on top of maintaining performance, which
strengthens the "controlled redesign" narrative. Separately, the absence
of a within-season fatigue signature suggests that whatever changes
Wheeler made to his mechanics have not come at the cost of detectable
in-season durability decline — though this says nothing about workload
management across a full career or long-term injury risk, which would
require actual biomechanical monitoring, not proxies from public data.

## Repo structure

```
wheeler-workload-fatigue-study/
├── data/
│   └── wheeler_release_data.csv
├── scripts/
│   ├── workload_fatigue_analysis.py
│   └── ep_chart_style.py
└── outputs/
    ├── torque_proxy_trend_{EN,ES}.png
    ├── within_season_fatigue_{EN,ES}.png
    └── season_summary_torque_proxy.csv
```

## Reproduce the analysis

```bash
git clone https://github.com/ejimenezperformance/wheeler-workload-fatigue-study.git
cd wheeler-workload-fatigue-study
pip install pandas matplotlib numpy
python scripts/workload_fatigue_analysis.py
```

## Methodology

- **Data source:** same pitch-level Statcast dataset as
  `wheeler-dri-case-study` (19,021 pitches, 2020-2026): game date, pitch
  type, release speed, release position, arm angle.
- **Torque proxy:** `(arm_angle - 2020_baseline_angle) / 10 * 4.23 Nm`,
  applied per pitch and averaged by season. The 4.23 Nm/10° relationship
  is cited from Driveline Baseball (2026) reporting on elbow varus torque
  and arm angle.
- **Within-season fatigue:** monthly mean velocity minus that season's
  own overall mean, plotted by month across all six seasons. Months with
  fewer than 20 pitches were excluded to avoid small-sample noise (e.g.,
  partial appearances in March/November).

## Limitations

- **The torque proxy is not a biomechanical measurement.** It is a
  linear extrapolation from one cited literature relationship (arm angle
  → torque) applied to Statcast release-position data. It does not
  account for velocity, workload, pitch type mix, or individual anatomy
  — all of which affect real elbow loading. Treat the Nm figures as
  illustrative, not clinical.
- **A single pitcher, six seasons.** This is not a population study;
  findings here describe Wheeler specifically and shouldn't be
  generalized to other pitchers without independent validation (see
  `league-arm-angle-study` for the league-wide arm angle analysis this
  portfolio already completed).
- **Absence of a fatigue signature in this data doesn't rule out
  fatigue.** It means velocity alone, aggregated monthly, doesn't show
  one for this pitcher across these seasons — real fatigue could still
  show up in metrics not analyzed here (spin rate decay, release point
  drift within a single outing, etc.).
- **Health/injury history is not incorporated.** This analysis uses only
  publicly available pitch-tracking data, not medical records, training
  logs, or IL history, which would be necessary for any real injury-risk
  assessment.

## Contact

**Emerson Jiménez** — Strength & Conditioning Coach, Baseball Performance
Specialist. [Emerson Performance](https://github.com/ejimenezperformance) ·
[@emersonperformance](https://instagram.com/emersonperformance)

---

*EP-TSP framework and design © Emerson Performance. Statcast/Baseball
Savant data is public domain, non-commercial use.*
