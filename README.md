In the winter of 1950–51, avalanches killed 95 people in Swiss buildings and on roads and ski runs. In the past 20 years they have killed 8. Avalanches still kill about 21 people a year in Switzerland, nearly all of them touring in the backcountry or skiing off-piste. This dataset counts the deaths each year since 1936–37 and says where people were.

Updated annually, after the avalanche year ends in September (see Upkeep).

## What stands out

- **The winter of 1950–51 was the worst by far.** Avalanches killed 99 people in Switzerland, all but four in buildings or on roads, railways and ski runs. The next worst years, 1942 and 1970, had 56 deaths each.
- **Deaths in buildings and on roads have almost stopped.** Up to 1976 more than four in ten people killed were in or near buildings or on roads, railways and ski runs. In the past 20 years it was one in fifty, and 15 of those years had none. The last deaths recorded in or around a building were in February 1999.
- **Off-piste deaths rose, then levelled off.** They averaged one a year up to 1946, about nine a year in 1977–1986 and about six in the past ten years.
- **Touring kills about as many people as it did 80 years ago.** The average was 13 a year up to 1946 and is 13 now, after a peak of 20 in 1977–1986.
- **The latest year was a little below average.** Avalanches killed 18 people in 2025–26: 12 touring and 6 off-piste.

## Data

### data/avalanche-deaths.csv

One row per year: all deaths, where they happened, the number of fatal accidents and the 20-year average. A year runs from October to September and is named by the year it ends, so 1951 means October 1950 to September 1951.

### data/by-ten-years.csv

Average deaths a year in nine ten-year periods, counted back from the latest year.

## What the two groups mean

- **Controlled terrain:** in or just outside buildings, including high building sites, and on roads, railways, ski runs and marked winter paths. An authority, such as a road or ski area manager, is responsible for safety here. It includes people working there, and routes that were temporarily closed.
- **Uncontrolled terrain:** everywhere else. Touring covers trips on skis, snowboard, snowshoes or foot in the backcountry. Off-piste means away from the open runs, usually reached from the top of a ski lift. People judge the danger for themselves.

## Caveats

- **Switzerland only.** The 99 deaths in 1950–51 don't include those elsewhere in the Alps. SLF's file also has five accidents in Liechtenstein, which killed six people; they are left out here.
- **Twelve deaths are "unclear".** The record puts them in both groups or in neither.
- **These are counts, not risk.** The data doesn't say how many people go touring or off-piste.
- **The data gives no causes.** A [2016 study led by SLF](https://doi.org/10.5194/gh-71-147-2016) says the fall in controlled terrain across the Alps "may be explained by" avalanche barriers, building rules, closing threatened areas and setting off avalanches on purpose with explosives.

## Source and licence

WSL Institute for Snow and Avalanche Research SLF ([www.slf.ch](https://www.slf.ch)), retrieved on 23 December 2026.

Years to 2024–25: [Fatal avalanche accidents in Switzerland since 1936/37](https://doi.org/10.16904/envidat.412), on EnviDat. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SLF's [terms](https://www.slf.ch/en/services-and-products/slf-data-service/) add that "there must be a clearly visible reference to the data source".

2025–26: SLF's table of [accidents of the past 20 years](https://www.slf.ch/en/avalanches/avalanches-and-avalanche-accidents/avalanche-accidents-of-the-past-20-years/), which "may be used stating our copyright and the date of your download". Copyright: WSL Institute for Snow and Avalanche Research SLF. The table and the accident file give the same deaths, kind by kind, in all 19 years they share.

The totals also match SLF's [older yearly file](https://doi.org/10.16904/14) in all 85 years it covers, to 2021. That file has a different licence (ODbL), so it was used only as a check. The yearly sums, groups and averages are DataHub's calculations.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/swiss-avalanche-deaths/blob/main/.github/workflows/update.yml) downloads both SLF sources on 23 October and 23 January. A new year comes first from SLF's table, then from the accident file once SLF adds it. The build stops if the two disagree, a year is missing or an accident repeats. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
