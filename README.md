# Six groups, and two that must not share an offer

A mall has 200 loyalty-card customers and one tempting shortcut: aim the campaign at people who earn more. That shortcut is wrong. Annual income and the spending score move together by **0.01**. Two groups earn about the same, **$87k** and **$89k**, and their scores are **82** and **17**.

**The decision.** Gender stays out of the model. Six groups is the smallest split that separates offers, and it is the silhouette peak (**0.428**). The first hypothesis to test is one offer on the **33** quiet high earners. The smaller arm is **16**. Hold the **39** high scorers out of that test. On a score stand-in, 16 per arm has 80% power for a gap of **10.2 points**, and **28%** power for a **5-point** gap. A null result would not show that the group ignores price.

The right-hand side of the chart is the whole case. Past about $70k, customers split into a high-score cloud and a low-score cloud. One campaign for "high income" would write to both.

![Income against spending score. Above about $70k the customers split into a high-score group and a low-score group.](reports/images/income_vs_spending.png)

*Before any model. The dashed lines are a briefing cut at $40k, $70k, score 40, and score 60. Orange is the group to test. Green is the group to hold out of that test.*

The spending score is a score the mall assigned, from 1 to 100. A live product would measure spend, a published app, a paid plan, or a renewal. The method below is what transfers. None of the offers is a measured lift.

## Why the business should care

One campaign aimed at "affluent customers" mixes two opposite people. The high scorers are **39 customers, 19.5% of the file, and about 32% of the score**. The quiet high earners are **33 customers, 16.5% of the file, and about 6% of the score**. Discounting both is a guess: the high scorers might value a discount too, and the quiet high earners might need something other than price. You cannot tell until you test one group and hold the other out.

![Share of customers against share of spending score. High spenders hold about a third of the score with a fifth of the people. Quiet high earners hold about a fifth of the people and a thin slice of the score.](reports/images/group_shares.png)

*Same briefing cut, before the model. Blue is headcount. Orange is score mass. The two high-income rows are the ones that must not share an untested offer.*

The same split, on a product that sells plans and credits, is a set of hypotheses. This file has no revenue, no plan, and no experiment.

| What the business watches | What this file shows | Hypothesis a test would have to show |
|---|---|---|
| **Activation** | Priority can pay and barely acts: 33 people, score 17. | A first-success path moves people who look ready and have not arrived. People who already arrived stay off that path until their own test. |
| **Free-to-paid conversion** | Same income, scores 82 and 17. Ability to pay is a poor proxy for action. | An offer on the low-action slice can raise conversion. Whether people who already act would also take a discount is a separate question. |
| **Gross margin** | A discount on Protect would land on 39 people who already hold about 32% of the score. | Holding them out of the first test protects margin. It does not prove they would ignore a discount. Discount cost per customer is the guardrail. |
| **Retention** | Protect already spends. A discount might teach that group to wait for the next one. | Watch their spend during the Priority test. A drop would mean the test is training the best customers to wait. |
| **ARPU and packaging** | Two groups with the same income use the product in opposite ways. | Plan price is a weak stand-in for usage. Split the high plan by behavior before changing the price. |
| **CAC payback** | The two middle groups are 84 people, 42% of the file, with scores of 49 and 48. | One standard offer is the hypothesis. A deeper discount for the middle is a different test, with its own sample size. |
| **Credit design** | 23 young customers score 78 on an income of $25k. | A cheaper path is the hypothesis. A discount is not ruled out, and 23 people cannot show that either offer failed. |

## Highlights

- **The obvious proxy failed, and the failure is quantified.** Income and spending score correlate at 0.01. Age and score correlate at −0.33. The campaign cannot be "target high income."
- **Gender was removed, not waved away.** The three PCA axes that used to be "the model" still carry a gender weight of **0.06**. Dropping that axis leaves the same groups as leaving gender in (adjusted Rand **1.00**). Taking the column out changes the groups (adjusted Rand **0.67**). The model is K-means on scaled age, income, and score. PCA of those three columns, kept in full, is only a rotation.
- **A simpler k was turned down for a reason.** Five groups, no PCA and no gender, score silhouette **0.417** and put **0** customers in a young high-score group. Six groups score **0.428** and separate **23**. Seven drops back to **0.417** and adds another middle, not a new offer. The next highest silhouette is k=9 at **0.418**.
- **The groups come back.** Ten starts across 30 seeds: mean adjusted Rand **0.99**, worst **0.94**. One start falls to **0.55**, so the pipeline keeps 10 starts. On 200 resamples the mean is **0.93** and the 10th percentile is **0.86**. Priority and Protect clear an overlap of 0.80 on every draw. All three budget sets clear it on **189 of 200** draws.
- **The test is sized.** Priority is 33 people, so the smaller arm is 16. At alpha 0.05 and 80% power that arm sees a gap of **10.2 points** on the score stand-in (effect **1.02**). A 5-point gap needs **64 per arm**. The score spread is a planning stand-in, not spend.

![Agreement of 200 resamples with the full-file groups. Most draws sit above 0.9. A dashed line marks 0.8.](reports/images/resample_agreement.png)

*Each bar is a resample of the 200 customers. The dashed line is the 0.80 agreement bar fixed before the draws were read. A few draws fall apart. The budget sets still overlap.*

## The six groups

File average: age 39, income $61k, spending score 50, 56% women. 200 rows, no missing values. Shares below are the model, not the briefing cut in the charts above.

| Group | People | Age | Income | Score | Share of score | Hypothesis |
|---|---:|---:|---:|---:|---:|---|
| Protect | 39 (19.5%) | 33 | $87k | 82 | 32% | Hold out of the first test. A discount here might only buy behavior the file already shows. Untested. |
| Priority | 33 (16.5%) | 42 | $89k | 17 | 6% | First test. High income, low score. A discount is one candidate, not a proven need. 58% men, against 44% in the file: wording only. |
| Young, small wallet | 23 (11.5%) | 25 | $25k | 78 | 18% | A lower price might fit this wallet. A discount is not ruled out. |
| Older middle | 45 (22.5%) | 56 | $54k | 49 | 22% | One standard offer, shared with the younger middle. |
| Younger middle | 39 (19.5%) | 27 | $57k | 48 | 19% | Same standard offer. Women are 64%, eight points above the file, inside the ten-point band. |
| Low score, small wallet | 21 (10.5%) | 46 | $26k | 19 | 4% | A light offer is a later hypothesis. Not the first test. |

Clusters 2 and 3 sit at the same high income. Their scores do not overlap. Cluster 4 is young, on a small income, with a high score. Clusters 0 and 1 are the middle, separated by age. Cluster 5 is the low-income, low-score corner the five-group model had folded into the middle.

![Boxplots of age, income, and spending score for the six groups.](reports/images/cluster_boxplots.png)

*Cluster 3 is Protect. Cluster 2 is Priority. Cluster 4 is the young, small wallet. Cluster 5 is the low score on a small wallet. Clusters 0 and 1 are the two middles.*

## The pipeline, and the decision at each step

Read the notebooks in this order.

1. [Who should get a different offer?](notebooks/01-who-should-get-a-different-offer.ipynb)
2. [Six groups and the offer for each](notebooks/02-six-groups-and-the-offer-for-each.ipynb)

```text
mall_customers.csv
        │
        ▼
drop CustomerID ──► gender stays on the profile, out of the distance
        │
        ▼
scale age, income, score
        │
        ▼
reject "PCA removes gender" ──► gender-in and PCA-3 match (Rand 1.00)
        │                         gender-out differs (Rand 0.67)
        ▼
choose k on the scaled columns ──► K-means, k = 6, 10 starts
        │
        ▼
30 seeds and 200 resamples
        │
        ▼
centers back in years, dollars, and score
        │
        ▼
hypotheses per group, and a test sized to 16 per arm
```

**1. Open the file and set the question.** The question is which customers should get a different offer. CustomerID is an identifier, so it leaves the model. The briefing label that cuts income and score by hand stays out too. Feeding it in would hand the model the answer.

**2. Test the shortcut before modeling.** Histograms, a correlation heatmap, and a scatter of income against score. The income-to-score correlation is 0.01, so "high income" is not one audience. Hand-drawn corners (income at $40k and $70k, score at 40 and 60) make the shapes visible before any algorithm. Those cuts are a briefing. The model is allowed to move them.

**3. Scale, and leave gender out.** Income runs from 15 to 137. The score runs from 1 to 99. Age runs from 18 to 70. Unscaled, the wider numbers would decide the groups. `StandardScaler` puts each number at mean 0 and spread 1. Gender does not enter that table. The exploration already showed the boxes overlap.

**4. Do not use PCA to drop gender.** Five prepared columns, with gender included, still put a gender weight of **0.06** on the three axes an earlier model kept. K-means on those three axes matches K-means on the five columns with no PCA (adjusted Rand **1.00**). K-means on the three scaled numbers, gender removed, matches that partition at only **0.67**. Removing the column is what removes gender. On those three numbers, PCA that keeps all three axes explains **100%** and does not change distances, so the final model has no PCA step.

**5. Choose 6 groups on the scaled columns.** Elbow and silhouette run from k = 2 to k = 10. Inertia keeps falling. Silhouette at 4, 5, 6, and 7 is 0.404, 0.417, 0.428, and 0.417. Five groups put **0** customers in a young high-score set, so the cheaper-offer hypothesis disappears. Six groups separate **23**. Seven does not add an offer. **Six is the smallest k that separates offers that should differ, and it is the peak.**

**6. Fit one pipeline, then try to break it.** `Pipeline` chains `StandardScaler` and `KMeans(n_clusters=6, n_init=10, random_state=42)`. The centers come back through the scaler into age, income, and score. Stability was scored against that fit. A budget set "comes back" when its overlap with the full-file set is at least 0.80, a bar set before the resamples were read. Ten starts agree (mean adjusted Rand 0.99, worst 0.94). One start does not (worst 0.55). Two hundred resamples average 0.93. Priority and Protect come back on all 200 draws. The young high-score set comes back on 189.

**7. Turn the groups into hypotheses.** Profiles, a rotatable 3D chart, and boxplots are calls to `notebooks/src/plots.py`. The charts support the table above. They are not a measured response to an offer.

**8. Size the test before anyone reads a null as an answer.** Priority has 33 customers, so the arms are 16 and 17. Power uses the smaller arm, a two-sided test, alpha 0.05, and a target of 80%. The spending score inside Priority has a spread of **9.96 points**. That spread is not spend. It is the stand-in for planning.

| Gap on the score stand-in | Power with 16 per arm | Customers per arm for 80% power |
|---|---:|---:|
| 5 points (about half a standard deviation) | 28% | 64 |
| 8 points (effect 0.80) | 59% | 26 |
| 10 points | 78% | — |
| 10.2 points (effect 1.02) | 80% | 16 |

If the real spend spread is wider, the required file is larger. Recompute before launch. A miss on 16 per arm can be the wrong offer, or a lift below 10.2 points on this stand-in. It is not evidence that the group is insensitive to price. High scorers might respond to a discount too. That is a later test.

## What is in the folder

| Path | What it is |
|---|---|
| `data/mall_customers.csv` | Source file. 200 customers, five columns. |
| `data/customers_with_offer_groups.csv` | The same customers with the group each one landed in. |
| `models/offer_groups_pipeline.pkl` | The fitted pipeline. Rerun notebook 02 to rebuild it. |
| `reports/images/` | The charts the notebooks save. |
| `references/data-dictionary.md` | Column definitions. |
| `notebooks/src/plots.py` | Every chart, and the profile cards. |
| `notebooks/src/checks.py` | Seed agreement, resample overlap, and the power calculation. |
| `notebooks/src/config.py` | Paths to the data, the model, and the images. |

Stack: Python, pandas, scikit-learn (`ColumnTransformer`, `StandardScaler`, `OneHotEncoder`, `PCA`, `KMeans`, `Pipeline`), statsmodels (the power calculation), matplotlib, seaborn, and a Plotly 3D chart. `OneHotEncoder` and `PCA` are in the gender check. They are not in the saved model.
