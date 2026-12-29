# Case 1: "no data" read as "no rain"

| | |
|---|---|
| Project | [odlscan 0.1](https://github.com/panoherbe/odlscan/tree/722e863), analysis of open data from Germany's radiation monitoring network, 2 November 2026 |
| Who wrote it | An AI agent wrote code and tests, directed by the author of this repository |
| Tests | 13 of 13 passed on Linux and Windows ([record](https://github.com/panoherbe/odlscan/commit/722e863)) |
| Claim | 139 regional rises in the dose rate happened "without rain at the gauge" ([report, section 4](https://github.com/panoherbe/odlscan/blob/722e863/nachweis/2026-11-02/BERICHT.md), in German) |
| Second source | Hourly rain record of the German weather service ([DWD Open Data](https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/precipitation/recent/)), read again and directly by [check.py](check.py), for each event from the nearest gauge that reported |
| Expected | No rain in all 139 cases |
| Found, 29 December 2026 | **Rain in 103**, no rain in 24, no reading within 20 km in 12 ([every event](result-2026-12-29.csv)) |
| Result | **Disagreement.** The claim does not hold |
| Decision by a person | Open. An AI review found the gap in the data the next day; since [version 0.2.0](https://github.com/panoherbe/odlscan/commit/8a1fa0f) the report lists cases without gauge data separately. The rain found here is new |

**How it happened.** For 116 of the 139 events odlscan 0.1 had no gauge readings, mostly because the weather service's hourly
record ended earlier than the radiation data that day, and in part because the nearest gauge no longer reports. The program stored this in its event list, but the table in the
report did not show it and said "without rain".

**Why the tests did not see it.** The tests for this step used rain series without gaps.

**What to take along.** When a result says that something did *not* happen, first check that somebody was looking. Then ask
the one who was.

**Limits.** odlscan had used the same weather service, the same distance and the same rain limit; new are the complete record
and the choice of a gauge that reported. For events longer than one hour, the check reads the whole event; odlscan read
only the hours around the peak. "Rain" means at least 0.1 mm at that gauge in one of the hours from two before
the event to one after it. The gauge can be up to 20 km away. One of the 12 open events belongs to a probe that is no longer
in the station list. The weather service checks its recent data only in part, so numbers can change slightly in later runs.

**One more lesson.** The first version of this check took the nearest gauge even when it had closed, and counted 69 events with
rain. Two independent reviewers, both AI agents, found that. The check itself had read "no data" too quickly.

Data: Bundesamt für Strahlenschutz (dl-de/by-2-0); Deutscher Wetterdienst (CC BY 4.0), values compared with the event list.
