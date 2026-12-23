In the winter of 1950–51, avalanches killed 95 people in Swiss buildings and on roads and ski runs. In the past 20 years, to September 2026, they have killed 8. Avalanches still kill about 21 people a year in Switzerland, nearly all of them touring in the backcountry or skiing off-piste. This dataset counts the deaths each year since 1936–37 and says where people were.

Updated annually, after the avalanche year ends in September (see Upkeep).

## What stands out

- **The winter of 1950–51 was the worst by far.** Avalanches killed 99 people in Switzerland, all but four in buildings or on roads, railways and ski runs. The next worst years, 1942 and 1970, had 56 deaths each.
- **Deaths in buildings and on roads have almost stopped.** Up to 1976 they were more than four in ten of the total, counting railways and ski runs too. In the past 20 years they were one in fifty, and 15 of those years had none. The last deaths recorded in or around a building were in February 1999.
- **Off-piste deaths rose, then fell back.** They averaged one a year up to 1946, about nine a year in 1977–1986 and about six in the past ten years.
- **Touring deaths go up and down with no clear trend.** They averaged 13 a year in 1937–1946, 20 in 1977–1986, 17 in 2007–2016 and 13 in the past ten years. Single winters range from 5 to 19 in that last stretch alone.
- **The latest year was a little below average.** Avalanches killed 18 people in 2025–26: 12 touring and 6 off-piste.

## Data

### data/avalanche-deaths.csv

One row per year: all deaths, where they happened, fatal accidents and the 20-year average. A year runs from October to September and is named by the year it ends, so 1951 means October 1950 to September 1951.

### data/by-ten-years.csv

Average deaths a year in nine ten-year periods, counted back from the latest year.

## What the two groups mean

- **Controlled terrain:** in or just outside buildings and on roads, railways, ski runs and marked winter paths. An authority, such as a road or ski area manager, is responsible for safety. People at work and routes closed for a time are included.
- **Uncontrolled terrain:** everywhere else, where people judge the danger for themselves. Touring covers trips on skis, snowboard, snowshoes or foot in the backcountry. Off-piste means away from the open runs, usually reached from the top of a ski lift.

## Caveats

- **SLF gives two totals for 1950–51.** Its [articles on that winter](https://www.slf.ch/en/metanavigation/im-fokus/avalanche-winter-1951/) say 98 deaths; its accident file, used here, has 99.
- **Switzerland only.** The 99 deaths in 1950–51 don't include those elsewhere in the Alps. SLF's file also has five accidents in Liechtenstein, which killed six people; they are left out here.
- **Twelve deaths are "unclear".** The record puts them in both groups or in neither.
- **These are counts, not risk.** The data doesn't say how many people go touring or off-piste.
- **The data gives no causes.** A [2016 study led by SLF](https://doi.org/10.5194/gh-71-147-2016) says the fall in controlled terrain across the Alps "may be explained by" avalanche barriers, building rules, closing threatened areas and setting off avalanches on purpose with explosives.

## Source and licence

WSL Institute for Snow and Avalanche Research SLF ([www.slf.ch](https://www.slf.ch)), retrieved on 23 December 2026.

Years to 2024–25: [Fatal avalanche accidents in Switzerland since 1936/37](https://doi.org/10.16904/envidat.412), on EnviDat. Licence: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). SLF's [terms](https://www.slf.ch/en/services-and-products/slf-data-service/) add that "there must be a clearly visible reference to the data source".

2025–26: SLF's table of [accidents of the past 20 years](https://www.slf.ch/en/avalanches/avalanches-and-avalanche-accidents/avalanche-accidents-of-the-past-20-years/), which "may be used stating our copyright and the date of your download". Copyright: SLF. The table and the accident file agree, kind by kind, in all 19 years they share.

The totals also match SLF's [older yearly file](https://doi.org/10.16904/14) in all 85 years it covers, to 2021. That file has a different licence (ODbL), so it was used only as a check. The sums and averages are DataHub's.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/swiss-avalanche-deaths/blob/main/.github/workflows/update.yml) downloads SLF's table of the past 20 years on 23 October and 23 January, which brings in each new year. The build stops if the table and the accident file disagree or a year is missing. The accident file is downloaded by hand, because EnviDat asks automated programs to stay off its dataset pages: run `scripts/fetch.py --all` and then `scripts/build.py` (Python 3, standard library only).
