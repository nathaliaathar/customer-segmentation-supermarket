# Data dictionary

Mall customers (`mall_customers.csv`): 200 rows, 5 columns, no missing values.

`customers_with_offer_groups.csv` is the same file plus `cluster`. Gender is kept so each group can be described. It is not an input to the grouping model. The spending score is assigned by the mall. It is not revenue and not a response to an offer.

| Column name               | Description                                              | Data type   |
|---------------------------|----------------------------------------------------------|-------------|
| `CustomerID`              | Unique customer identifier, from 1 to 200                | Numeric     |
| `Gender`                  | Customer gender: `Male` or `Female`                      | Categorical |
| `Age`                     | Customer age in years, from 18 to 70                     | Numeric     |
| `Annual Income (k$)`      | Annual income in thousands of dollars, from 15 to 137    | Numeric     |
| `Spending Score (1-100)`  | Spending score assigned by the mall, from 1 to 99        | Numeric     |
