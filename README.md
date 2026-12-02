# Five offers, not one campaign for "high income"

A mall has 200 loyalty-card customers and one tempting shortcut: aim the campaign at people who earn more. That shortcut is wrong. Annual income and the spending score move together by **0.01**. Two groups earn about the same, **$87k** and **$89k**, and their scores are **82** and **17**.

**The decision.** Keep the 39 high spenders off the discount. Test one offer on the 34 high earners who barely spend. Give the 22 young, high-score customers a cheaper offer. Send one standard offer to the other 105. Gender does not get its own campaign.

The right-hand side of the chart is the whole case. Past about $70k, customers split into a high-score cloud and a low-score cloud. One campaign for "high income" would write to both.

![Income against spending score. Above about $70k the customers split into a high-score group and a low-score group.](reports/images/income_vs_spending.png)

*Before any model. The dashed lines are a briefing cut at $40k, $70k, score 40, and score 60. Orange is the test. Green is the group to protect.*

The spending score is a score the mall assigned, from 1 to 100. A live product would measure spend, a published app, a paid plan, or a renewal. The method below is what transfers.

## Why the business should care

One campaign aimed at "affluent customers" mixes two opposite people. The high spenders already hold **32% of the score** with **20% of the customers**. The quiet high earners are **17% of the customers** and **6% of the score**. Discounting both groups buys nothing from the first and may be the only way to move the second. You cannot tell which until you split them.

![Share of customers against share of spending score. High spenders hold about a third of the score with a fifth of the people. Quiet high earners hold about a fifth of the people and a thin slice of the score.](reports/images/group_shares.png)

*Same briefing cut. Blue is headcount. Orange is score mass. The middle is the largest bar and an average customer. The two high-income rows are the ones that must not share an offer.*

The same split, on a product that sells plans and credits, changes the metrics a growth team actually owns:

| What the business watches | What this file shows | How the same move helps |
|---|---|---|
| **Activation** | Priority can pay and barely acts: 34 people, score 17. | Build the first-success path for people who look ready and have not arrived. Leave people who already arrived on the path they use. |
| **Free-to-paid conversion** | Same income, scores 82 and 17. Ability to pay is a poor proxy for conversion. | Test the offer on the low-action slice. Conversion there can rise while people who already pay stay off the discount. |
| **Gross margin** | A discount on Protect lands on 39 people who already hold 32% of the score. | Margin rises when the discount stops landing on behavior you already have. Discount cost per customer is the guardrail. |
| **Retention** | Protect already spends. A discount can teach that group to wait for the next one. | Keep acquisition offers off the retained, high-use group. Watch that their spend does not fall during the test. |
| **ARPU and packaging** | Two groups with the same income use the product in opposite ways. | Plan price is a weak stand-in for usage. Split the high plan by behavior before changing the price or the package. |
| **CAC payback** | The two middle groups are 105 people, 53% of the file, with scores of 42 and 45. | A broad middle campaign buys headcount. One standard offer keeps acquisition spend on the slice that can pay it back. |
| **Credit design** | 22 young customers score 79 on an income of $26k. They are active on a small wallet. | A cheaper path keeps heavy use profitable and keeps beginners from bouncing off a premium price. |

None of these rows is a measured lift. The file has no revenue, no plan, and no experiment. The rows are the offer plan, and the test that would prove it.

## Highlights

- **The obvious proxy failed, and the failure is quantified.** Income and spending score correlate at 0.01. Age and score correlate at −0.33. The campaign cannot be "target high income."
- **The missed group has a size.** Priority is 34 customers, age 41, income $89k, score 17. Protect is 39 customers, age 33, income $87k, score 82. Same wallet. A 65-point gap in behavior.
- **Value and headcount are different numbers.** Protect is 20% of people and 32% of the score. Priority is 17% of people and 6% of the score. The young high-score group is 11% of people and 17% of the score.
- **A slightly prettier model was turned down.** On the final feature space, 6 groups score a silhouette of 0.42 and 5 groups score 0.41. The sixth group does not change an offer, so the model stays at 5.
- **Gender was tested and then kept out of the offer.** The file is 56% women. Only the younger middle (66% women) and Priority (59% men) lean by 10 points or more. The offer stays the same. The wording can change.
- **The next step is a test, with the metric named in advance.** Half of Priority gets the offer. Half does not. The metric is real spend per customer. Protect stays out, so margin and retention cannot be spent to manufacture a win.

## The five groups

File average: age 39, income $61k, spending score 50, 56% women. 200 rows, no missing values.

| Group | People | Age | Income | Score | Share of score | Offer |
|---|---:|---:|---:|---:|---:|---|
| Protect | 39 (20%) | 33 | $87k | 82 | 32% | Already spending. Keep this group off the discount. |
| Priority | 34 (17%) | 41 | $89k | 17 | 6% | The test. High income, almost no spending. |
| Young, small wallet | 22 (11%) | 25 | $26k | 79 | 17% | A cheaper offer. Active, with a small wallet. |
| Older middle | 58 (29%) | 56 | $48k | 42 | 24% | One standard offer, shared with the younger middle. |
| Younger middle | 47 (24%) | 28 | $50k | 45 | 21% | Same standard offer. 66% women, so the message can speak to them first. |

The model keeps that split and adds age. Clusters 2 and 4 sit at the same high income. Their scores do not overlap. Cluster 3 is young, on a small income, with a high score. Clusters 0 and 1 are the middle, separated by age.

![Boxplots of age, income, and spending score for the five groups.](reports/images/cluster_boxplots.png)

*Cluster 4 (purple) is Protect. Cluster 2 (green) is Priority. Cluster 3 (red) is the young, small wallet. Clusters 0 and 1 are the two middles.*

## The pipeline, and the decision at each step

Read the notebooks in this order.

1. [Who should get a different offer?](notebooks/01-who-should-get-a-different-offer.ipynb)
2. [Five groups and the offer for each](notebooks/02-five-groups-and-the-offer-for-each.ipynb)

```text
mall_customers.csv
        │
        ▼
drop CustomerID ──► scale age, income, score + one-hot gender
        │
        ▼
PCA, keep 3 axes (86% of the variation)
        │
        ▼
choose k on those same 3 axes ──► K-means, k = 5
        │
        ▼
centers back in years, dollars, and score
        │
        ▼
one offer per group, and a randomized test for Priority
```

**1. Open the file and set the question.** The question is which customers should get a different offer. CustomerID is an identifier, so it leaves the model. The briefing label that cuts income and score by hand stays out too. Feeding it in would hand the model the answer.

**2. Test the shortcut before modeling.** Histograms, a correlation heatmap, and a scatter of income against score. The income-to-score correlation is 0.01, so "high income" is not one audience. Hand-drawn corners (income at $40k and $70k, score at 40 and 60) make the same five shapes visible before any algorithm. Those cuts are a briefing. The model is allowed to move them.

**3. Scale, because K-means uses distance.** Income runs from 15 to 137. The score runs from 1 to 99. Age runs from 18 to 70. Unscaled, the wider numbers would decide the groups. `StandardScaler` puts each number at mean 0 and spread 1, so age gets an equal vote. Gender is a category, so `OneHotEncoder` writes Female and Male as two 0/1 columns. `ColumnTransformer` does both and drops every other column.

**4. Keep three PCA axes, and drop the gender axis.** Five prepared columns go in. Female and Male are the same fact written twice, so one axis explains 0%. The axes that remain:

| Axis | Share | What it is |
|---|---:|---|
| PC1 | 38% | Age against spending score |
| PC2 | 29% | Income |
| PC3 | 19% | Age and spending score together |
| PC4 | 14% | Gender. Left out. |
| PC5 | 0% | The repeated gender column. Empty. |

Three axes keep **86%**. Two axes would drop a real spending pattern. Four would put gender back into the distance, after the exploration had already shown gender does not split spending. A rule of "keep every axis with eigenvalue above 1" would stop at two and throw away PC3. The business question overrules that rule.

**5. Choose 5 groups on the same axes the model uses.** Elbow and silhouette are computed on the 3 PCA axes, from k = 2 to k = 10. Inertia keeps falling, which it always does. Silhouette at 4, 5, and 6 is 0.40, 0.41, and 0.42. Four groups glue the young high-score customers into the middle and hide the cheaper offer. Six groups add a small low-income, low-score pocket and change no offer. **Five is the smallest k that separates offers that should differ.**

**6. Fit one pipeline and read the centers in original units.** `Pipeline` chains preprocessing, `PCA(n_components=3)`, and `KMeans(n_clusters=5, n_init=10, random_state=42)`. Several random starts, and the tightest fit is kept. K-means places each customer at the nearest center, then moves the center to the group average, and repeats. The cost it minimizes is inertia. The centers it returns sit in PCA space, so they are inverted back through PCA and the scaler before anyone reads them as age, income, and score. They match the group means.

**7. Turn the groups into actions.** Profiles, a rotatable 3D chart, and boxplots are calls to `notebooks/src/plots.py`. The charts support the table above. They are not the result.

**8. Prove it with a test, or do not roll it out.** Assign Priority at random. Half receive the offer, half stay in the file and receive nothing. The primary metric is spend per customer over a window chosen before the test starts. Discount cost is a guardrail. Protect is excluded, and Protect's spend is watched so a win on Priority cannot be paid for by training the best customers to wait. If the lift does not clear the discount, Priority is not waiting for a discount.

## What is in the folder

| Path | What it is |
|---|---|
| `data/mall_customers.csv` | Source file. 200 customers, five columns. |
| `data/customers_with_offer_groups.csv` | The same customers with the group each one landed in. |
| `models/offer_groups_pipeline.pkl` | The fitted pipeline. Rerun notebook 02 to rebuild it. |
| `reports/images/` | The charts the notebooks save. |
| `references/data-dictionary.md` | Column definitions. |
| `notebooks/src/plots.py` | Every chart. The notebooks call these functions. |
| `notebooks/src/config.py` | Paths to the data, the model, and the images. |

Stack: Python, pandas, scikit-learn (`ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `PCA`, `KMeans`, `Pipeline`), matplotlib, seaborn, and a Plotly 3D chart.
