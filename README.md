# Second Source

**Checks that do not share an author with the code.**

When one AI agent writes an analysis and also its tests, the tests share its misunderstandings. Second Source looks for
evidence from somewhere else: a published total, an earlier release, a conservation law, the raw record behind a number.
Each check names its outside source, runs as a small script and ends in a card that a person can read in a minute.
The person decides.

## What is here today

| | |
|---|---|
| [Case 1](cases/001-no-data-read-as-no-rain/card.md) | An analysis written by an AI agent, 13 green tests, and 139 events "without rain". The weather service's own record shows rain in 103 of them, at a gauge within 20 km and between two hours before and one hour after the event. The project had disclosed the gap in its data the next day; the rain is new. [The check](cases/001-no-data-read-as-no-rain/check.py) reproduces it from public data. |
| [Card template](cases/card-template.md) | The form for every further case |
| [Protocol, draft 0](protocol-draft.md) | How second-source checks will be compared with ordinary tests, written before any measurement |

Run case 1 (Python 3.10 or newer, no packages, about a minute):

```sh
python3 cases/001-no-data-read-as-no-rain/check.py
```

## Status

First draft, December 2026. The tool itself comes next. Comments on the protocol are welcome as issues.

## Licence

Code: Apache-2.0 ([LICENSE](LICENSE)). Cards, protocol, result files and other texts:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Each card names the sources of its data and their licences.

Panagiotis Herbe · [panoherbe.com](https://panoherbe.com)
