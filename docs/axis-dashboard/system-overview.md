# The System Overview page

The System Overview is the page of one system. It shows the same metrics as the Overview tab, but for that system alone: the summary, the three key metrics, how they developed over the past year, and what lies behind each change. You open it from any list or chart that names a system. In short, it answers the following questions:

1. How is this system doing on [AI adoption](definitions.md#ai-adoption), [speed](definitions.md#speed), and [output quality](definitions.md#output-quality)?
2. How did these three metrics move together over the past year?
3. Did AI adoption change because of more AI-generated code, or because of less code overall?
4. Did speed change because of more pull requests, or because of a different number of developers?
5. Which quality dropped or improved, and where do I find the findings behind a score?

These questions are answered in two sections of the page:
* **System properties**: the summary, the three key metrics, and the metrics over time.
* **Metric sub-components**: one card each that explains what changed in AI adoption, speed, and output quality.

<img src="../images/axis-dashboard/system-overview/page.png" width="1000" />

The following sections explain how to use and interpret the elements of the System Overview. The period works as described in [Navigating Axis Dashboard](navigating.md#1-period).

## 1\. Opening a system

Use the breadcrumb to find out:  
_Where did I come from, and how do I get back?_
{: .faq }

Select a system name in a list, or a bubble in a chart, on the Overview, AI Adoption, Speed, or Output Quality tab to open the System Overview of that system. The page keeps the [period](definitions.md#period) you had selected. A [portfolio filter](definitions.md#portfolio-filter) does not apply to a single system, so it is cleared when you open one.

The page opens at the top, except when you came from a metric. On the Overview tab you can select a value in the system list, for example the speed of a system. The page then opens at the card that explains that metric. The same holds for the lists and the landscapes of the AI Adoption, Speed, and Output Quality tabs: they open the card of their own metric. The page briefly highlights the card.

The top bar shows where you are, in place of the tabs:

<img src="../images/axis-dashboard/system-overview/breadcrumb.png" width="1000" />

* **Breadcrumb:** the portfolio, followed by the system. Select the portfolio name to go back to the Overview tab.
* **Period:** works as on every other page.

When you opened the system from the AI Adoption, Speed, or Output Quality tab, the breadcrumb also names that tab, so you can return to it:

<img src="../images/axis-dashboard/system-overview/breadcrumb-from.png" width="1000" />

A system page you bookmarked or shared before the System Overview existed, for example the Speed tab of a system, still works. It opens the System Overview of that system at the card of that tab.
{: .attention }

## 2\. Summary

Use the summary to find out:  
_How is this system doing, in a few sentences?_
{: .faq }

The summary is the same as on the Overview tab, but about this system:

<img src="../images/axis-dashboard/system-overview/summary.png" width="900" />

* The first sentence gives the [AI adoption stage](definitions.md#ai-adoption-stage) of the system and whether adoption is increasing, stable, or decreasing compared with the [previous period](definitions.md#previous-period).
* The second sentence says whether productivity is increasing, stable, or decreasing, with the direction of speed and of output quality. Productivity decreases when either of them decreases.
* The indented sentence only appears when output quality decreased. It names the qualities that dropped most, at most two, with the size of the drop.

For the period **All** there is no previous period, so the summary only gives the stage and says that no comparison is available.

## 3\. Key metrics

Use the tiles to find out:  
_What is the AI adoption, speed, and output quality of this system in the period, and how do they compare with the period before?_
{: .faq }

The three tiles have the same elements as the tiles of the Overview tab, described under [Key metrics](dashboard.md#2-key-metrics): the status, the question with its period, the info icon, the metric with its marker on a bar, the tick for the previous period, and the trend.

<img src="../images/axis-dashboard/system-overview/tiles.png" width="900" />

What is different on this page:
* **A tile links to its card on this page.** Select a tile to jump to the card below that explains the metric.
* **The descriptions are about this system.** AI adoption is the share of new and changed code of the system that is AI-generated.
* **The footers open Sigrid Core.** The AI adoption and output quality tiles have a link to the matching page of the system in Sigrid Core, for more insight into AI adoption and an integral overview of the quality of the system. The Speed tile has no link.

Output quality describes the code your teams changed in the period. It does not replace the quality ratings of the complete system. The link at the bottom of the tile opens Sigrid Core for that.
{: .attention }

## 4\. Metrics over time

Use the chart card to find out:  
_How did AI adoption, speed, and output quality of this system develop together over the past year?_
{: .faq }

The card shows three [trends](definitions.md#trend) below each other, one for each metric, on one shared week axis of 52 weeks that ends with the [last complete week](definitions.md#last-complete-week):

<img src="../images/axis-dashboard/system-overview/over-time.png" width="900" />

* **AI adoption:** the percentage of new and changed code that is AI-generated. The highlighted band is the stage the system is in.
* **Speed:** pull requests per developer per week. The highlighted band is the [market average](definitions.md#market-average).
* **Output quality:** the output quality score from 0 to 100. The highlighted band is the market average.
* **Line color:** the line is colored by the zone each part lies in, as in the tiles.
* **Selected period:** a bar under the week labels marks the period you selected.
* **Last value:** the last value of every line is printed at its end.

Because the three charts share the week axis, you can see whether a change in output quality coincides with a change in speed or AI adoption.

### Hover

Hover over one of the charts to see the value of every metric in that week. A vertical line runs through all three charts, and every chart shows the value of the week in a dark label.

<img src="../images/axis-dashboard/system-overview/over-time-hover.png" width="900" />

You can also use the left and right arrow keys on a chart to step through the weeks. Select a chart, or press Enter on it, to jump to the card of its metric.

### Smoothing

Use **Smoothing** at the top right of the card to choose what every point is. [Smoothing](definitions.md#smoothing) is *4-week rolling* by default: every point is the metric over the 4 weeks ending in that week, so one unusual week does not dominate. Choose *weekly* to see every single week.

<img src="../images/axis-dashboard/system-overview/over-time-weekly.png" width="900" />

### Weeks without a value

A [week without a value](definitions.md#week-without-a-value) breaks the line: the line is never drawn at zero. A dotted line in the color of the line connects the week before the gap to the next week that has a value. Output quality has such weeks most often: a week without an analysis, or with fewer than 25 changed lines of code to judge, has no output quality score. In the *4-week rolling* view, such a week adds nothing, so a point is only missing when none of its 4 weeks has a value.

## 5\. What changed

The three cards below the key metrics explain what lies behind the change of each metric. They work in the same way, so this section first explains what they share.

Use a *What changed* card to find out:  
_Why did this metric move?_
{: .faq }

Every card has the same elements:

* **The comparison:** the info icon after the title tells which period the change is compared with, for example *Changes are compared with the 13 weeks before*. For the period **All**, there is no earlier period and so no change.
* **Smoothing:** the same control as above, at the top right of every card. The three cards share one choice: when you change it in one of them, all three change. It applies to the trends in these cards, not to the charts in the card above.
* **Rows:** one row for every part of the metric, with its name and a caption, its value, its change, a small trend, and the highest and lowest value of that trend.
* **The first row is the metric itself.** It repeats the value of its tile on a light blue background, because the tile is out of sight when you read the card.

Every other row has the elements below:

<img src="../images/axis-dashboard/system-overview/row-hover.png" width="900" />

* **Change:** how the value moved compared with the previous period. For AI adoption and for scores, this is the difference of the two values, written in %: an AI adoption that goes from 4.0% to 5.1% reads +1.1%, and a score that goes from 60 to 31 reads −29%. For speed and amounts of code, pull requests and developers it is a relative change in %: a doubling reads +100%. The arrow and its color show the [trend](definitions.md#trend): changes below 2.5% are [stable](definitions.md#stable).
* **Trend:** a small chart of the last 52 weeks. Its vertical scale is that of the row itself, from its lowest to its highest value, so it shows the shape of the change. The value beside it tells you the level. A score never gets a scale narrower than 5 points, so a small wobble is not drawn as a large change. Hover over a trend to see the value of that week in every row of the card.
* **Highest and lowest value:** *max* and *min* at the top and bottom of the trend are the highest and lowest value that is drawn in the trend. They are values of the trend, which is a 4-week rolling value or a weekly value, depending on the smoothing. They are not the value of the period. A card can therefore show a value of 0.05 with a *max* of 0.02.
* **Sigrid mark:** opens the matching page of the system in Sigrid Core. Hover over it to see which page.

Amounts of code are in thousands of lines (KLOC). When the previous period had very little code, a relative change can be very large, for example +4000% for a system that only just started. This is correct, but it says more about the previous period than about the change.
{: .attention }

### What changed in AI adoption

Use this card to find out:  
_Did AI adoption change because developers generated more code with AI, or because less code was written overall?_
{: .faq }

AI adoption is the share of new and changed code that is AI-generated, so it can change because the AI-generated code changed, because the code that was written changed, or both. The card has three rows:

<img src="../images/axis-dashboard/system-overview/card-ai-adoption.png" width="900" />

* **AI adoption:** the share in the period, with its change as the difference of the two shares.
* **AI-generated code:** the lines of [AI-generated code](definitions.md#ai-generated-code) in the period, with its relative change.
* **New and changed code:** all lines of [new and changed code](definitions.md#new-and-changed-code) in the period, with its relative change.

AI adoption is measured over [attributable code](definitions.md#attributable-code), the code for which Sigrid could tell whether it was AI-generated. The two amounts of code therefore need not divide exactly to the percentage. The info icon of the card says so.
{: .attention }

When a system had no new or changed code in the period, the card says *No attributable code* instead of the rows. The first analysis of a system is not counted as a change.

### What changed in speed

Use this card to find out:  
_Did speed change because more pull requests were merged, or because the team has a different size?_
{: .faq }

Speed is the number of pull requests merged per developer per week, so it can change because the number of pull requests changed, because the number of developers changed, or both. The card has three rows:

<img src="../images/axis-dashboard/system-overview/card-speed.png" width="900" />

* **Speed:** pull requests per developer per week in the period, with its relative change. The zone says whether it is below, at, or above the market average.
* **PRs merged:** the total number of [pull requests](definitions.md#pull-request-pr) merged in the period, with its relative change.
* **Active developers:** the average number of [developers](definitions.md#developer) per week, with its relative change.

Speed counts the weeks in which both pull requests and developers were recorded, while *PRs merged* counts every week that has pull request data. In a rare week with pull requests but no developer count, the three rows do not fit exactly. The info icon of the card says so.
{: .attention }

#### Developers: all or core

Use the **Developers** switch above the rows to see the numbers of the [core developers](definitions.md#core-developer) only. The rows then show speed per core developer per week, and the average number of core developers per week. *PRs merged* does not change. The switch only applies to this card. Without core developers, the speed row says *No core developers*.

<img src="../images/axis-dashboard/system-overview/card-speed-core.png" width="900" />

#### Systems without pull request data

Speed needs pull request and developer data, which Sigrid retrieves when developer activity is enabled for [Architecture Quality](../capabilities/architecture-quality.md). A system can have no pull request data at all. Pull requests and speed cannot be shown for such a system. The Speed tile, the Speed chart, and this card then say *No pull request data for this system available*, and the summary has no sentence about productivity. AI adoption and output quality are shown as usual.

A system with only a few pull requests (fewer than 5 in the 13 weeks ending with the period) is [inactive](definitions.md#active-system-speed) for speed. It has no speed, because a rate from a handful of pull requests would be misleading. The card still shows the number of pull requests and developers.
{: .attention }

### What changed in output quality

Use this card to find out:  
_Which quality changed most, and where do I find the findings behind the score?_
{: .faq }

The card has a row for the overall score, followed by the three qualities in a fixed order:

<img src="../images/axis-dashboard/system-overview/card-output-quality.png" width="900" />

* **Overall quality:** the [output quality](definitions.md#output-quality) score of the system, with the difference with the previous period.
* **Maintainability, security, reliability:** the [quality score](definitions.md#quality-score) of each quality, each with its own change and trend. The score is 0 to 100, and a higher score is better.
* **Architecture:** a placeholder that is not available yet. It has a link to the matching page in Sigrid Core.

Axis Dashboard shows the change in new code. Sigrid Core shows the context: the whole system, its history, and the findings behind the score. Use the Sigrid mark at the end of a row to open the page of that quality in Sigrid Core.

A quality that Sigrid has no measurements for, for example because your organization has no license for it, shows *Not licensed* in place of its score. It is never counted as zero. When you opened the system from a quality in the landscape of the Output Quality tab, the row of that quality is outlined.

## When data is missing

* **No pull request data:** see [Systems without pull request data](#systems-without-pull-request-data).
* **No new or changed code in the period:** the AI adoption tile and card say *No attributable code*. When the system also changed no code at all, the summary says *No code change* in that period, and that speed and output quality were not measured.
* **Not licensed:** when your organization is not licensed for a kind of data, a notice below the title says so, and the tile and rows of that metric say *Not licensed*.
* **The period All:** there is no previous period, so there are no changes, no arrows, and no ticks.

<img src="../images/axis-dashboard/system-overview/all-weeks.png" width="900" />

Select a longer period, for example 13 weeks, to include more weeks.

## Contact and support

Feel free to contact [SIG's support team](mailto:support@softwareimprovementgroup.com) for any questions or issues you may have after reading this documentation or when using Sigrid.
