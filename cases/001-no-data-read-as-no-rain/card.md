# Case 1: "no data" read as "no rain"

| | |
|---|---|
| Project | [odlscan 0.1](https://github.com/panoherbe/odlscan/tree/722e863), analysis of open data from Germany's radiation monitoring network, 2 November 2026 |
| Who wrote it | An AI agent wrote code and tests, directed by the author of this repository |
| Tests | 13 of 13 passed on Linux and Windows ([record](https://github.com/panoherbe/odlscan/commit/722e863)) |
| Claim | 139 regional rises in the dose rate happened "without rain at the gauge" ([report, section 4](https://github.com/panoherbe/odlscan/blob/e51522a/nachweis/2026-11-02/BERICHT.md), in German) |
| Second source | Hourly rain record of the German weather service ([DWD Open Data](https://opendata.dwd.de/climate_environment/CDC/observations_germany/climate/hourly/precipitation/recent/)), read again and directly by [check.py](check.py), for each event from the nearest gauge within 20 km that reported |
| Who wrote the check | Also an AI agent, directed by the same person. It was not the agent that wrote odlscan, but it had read odlscan's code. What comes from outside is the evidence: the readings of the weather service. Two more AI agents recounted the result with scripts of their own and got the same numbers |
| Expected | No rain in all 139 cases |
| Found, 29 December 2026 | **Rain in 103**, no rain in 24, no reading within 20 km in 12 ([every event with its readings](result-2026-12-29.csv)) |
| Result | **Disagreement.** The claim does not hold |
| Decision by a person | An AI review found the gap in the data the next day, and the author published the correction: [version 0.2.0](https://github.com/panoherbe/odlscan/commit/8a1fa0f) of 3 November 2026 says that 116 of the 139 events had no gauge data ([report, sections 4 and 8](https://github.com/panoherbe/odlscan/blob/e51522a/nachweis/2026-11-03/BERICHT.md), in German). New here is only this: in most of these cases it did rain |

**How it happened.** For 116 of the 139 events odlscan 0.1 had no gauge readings. In 73 cases the gauge's record ended
shortly before these hours, in 30 the nearest gauge had stopped reporting long before, in 4 it had a gap, and in 9 there was
no gauge within 20 km (counted from the raw data odlscan stored on 2 November). The program noted the missing readings in
its event list, but the table in the report did not show them and said "without rain".

**Why the tests did not see it.** The tests for this step used rain series without gaps.

**What to take along.** When a result says that something did *not* happen, first check that somebody was looking. Then ask
the one who was.

**The 7 events with gauge data in odlscan 0.1 and rain today.** In 5 of them (Fahretoft, Hörnum, Leck, Nebel, Wrixum, first hours
of 2 November, UTC) the old record ended inside the time window; the rain came in the hours after that. In 2 of them
(Bremerhaven-Weddewarden, Ilsfeld) the weather service has since marked the old zero readings of the nearest gauge as
missing; the next gauge recorded rain.

**Rules and limits**

- The window runs from two hours before the event to one hour after it. "Rain" means at least 0.1 mm in one of these hours.
  "No rain" needs a dry reading for every hour; this holds for all 24 cases. If hours were missing, the case would count as
  "incomplete"; there is none.
- odlscan used the same weather service, distance and rain limit. New are the complete record and the choice of a gauge that
  reported. For events longer than one hour, the check reads the whole event; odlscan read only the hours around the peak.
- The gauge can be up to 20 km away. Rain there does not prove that rain caused the rise.
- One of the 12 open events (Nindorf) belongs to a probe that is no longer in the station list, so no gauge could be looked up.
- The weather service still corrects recent data and keeps only about 18 months in this folder. Later runs can differ or
  become impossible, so the result file contains the readings used.

**What this check got wrong at first.** An earlier, unpublished version took the nearest gauge even when it had closed, and
counted rain in 69 events. Two AI reviewers noticed. The first published version called an event "no rain" even if only one
hour had a reading; a third AI reviewer noticed. The rule is strict now, and the numbers stayed the same.

Data: Bundesamt für Strahlenschutz (dl-de/by-2-0), station list and the dose rates behind odlscan's event list; Deutscher Wetterdienst (CC BY 4.0), rain
readings, matched to the events.
