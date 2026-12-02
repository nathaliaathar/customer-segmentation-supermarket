import numpy as np
from sklearn.cluster import KMeans
from sklearn.metrics import adjusted_rand_score, silhouette_score
from sklearn.preprocessing import StandardScaler
from statsmodels.stats.power import TTestIndPower

AGE = "Age"
INCOME = "Annual Income (k$)"
SCORE = "Spending Score (1-100)"
NUMERIC = [AGE, INCOME, SCORE]


def scaled_features(customers):
    # Title: Scale age, income, and score
    # Explanation: Give each number an equal vote before any grouping.
    scaler = StandardScaler()
    matrix = scaler.fit_transform(customers[NUMERIC])
    return matrix, scaler


def fit_labels(matrix, k, seed, n_init):
    # Title: Fit one K-means
    # Explanation: Return the group id of each customer.
    model = KMeans(n_clusters=k, random_state=seed, n_init=n_init)
    return model.fit_predict(matrix)


def score_k(matrix, k_values, seed):
    # Title: Score each number of groups
    # Explanation: Record inertia and silhouette on the scaled columns.
    inertia = {}
    silhouette = {}
    for k in k_values:
        model = KMeans(n_clusters=k, random_state=seed, n_init=10)
        labels = model.fit_predict(matrix)
        inertia[k] = model.inertia_
        silhouette[k] = silhouette_score(matrix, labels)
    return inertia, silhouette


def seed_agreement(matrix, k, reference, seeds, n_init):
    # Title: Refit across random seeds
    # Explanation: Measure whether a new start recovers the same groups.
    scores = []
    for seed in seeds:
        labels = fit_labels(matrix, k, seed, n_init)
        scores.append(adjusted_rand_score(reference, labels))
    return np.asarray(scores)


def _budget_sets(customers, labels):
    # Title: Mark the three budget groups
    # Explanation: Use each group's average income and score, not a hand label.
    frame = customers.copy()
    frame["_cluster"] = labels
    means = frame.groupby("_cluster")[[INCOME, SCORE]].mean()

    def members(test):
        chosen = [cluster for cluster, row in means.iterrows() if test(row)]
        if not chosen:
            return set()
        return set(np.flatnonzero(np.isin(labels, chosen)))

    return {
        "Priority": members(lambda row: row[INCOME] > 70 and row[SCORE] < 40),
        "Protect": members(lambda row: row[INCOME] > 70 and row[SCORE] > 60),
        "Young high score": members(lambda row: row[INCOME] < 40 and row[SCORE] > 60),
    }


def budget_sizes(customers, labels):
    # Title: Count the three budget groups
    # Explanation: Report how many customers sit in each offer set.
    return {name: len(members) for name, members in _budget_sets(customers, labels).items()}


def _jaccard(left, right):
    # Title: Compare two customer sets
    # Explanation: Share of the union that sits in both sets.
    union = left | right
    if not union:
        return 0.0
    return len(left & right) / len(union)


def resample_check(customers, matrix, k, reference, draws, seed):
    # Title: Refit on resampled customers
    # Explanation: Score agreement, and whether each budget set comes back.
    rng = np.random.default_rng(seed)
    reference_sets = _budget_sets(customers, reference)
    agreement = []
    overlaps = {name: [] for name in reference_sets}
    n_rows = len(matrix)
    for _ in range(draws):
        sample = rng.integers(0, n_rows, n_rows)
        model = KMeans(n_clusters=k, random_state=seed, n_init=10).fit(matrix[sample])
        labels = model.predict(matrix)
        agreement.append(adjusted_rand_score(reference, labels))
        found = _budget_sets(customers, labels)
        for name, baseline in reference_sets.items():
            overlaps[name].append(_jaccard(found[name], baseline))
    return np.asarray(agreement), {name: np.asarray(values) for name, values in overlaps.items()}


def detectable_gap(n_per_arm, spread, alpha=0.05, power=0.8):
    # Title: Size the smallest visible gap
    # Explanation: Convert 80% power into a score gap for this arm size.
    effect = float(
        TTestIndPower().solve_power(
            effect_size=None,
            nobs1=n_per_arm,
            alpha=alpha,
            power=power,
            ratio=1,
            alternative="two-sided",
        )
    )
    return effect, effect * spread


def arms_for_effect(effect, alpha=0.05, power=0.8):
    # Title: Count the arms a smaller gap needs
    # Explanation: Hold power at 80% and solve for customers per arm.
    return float(
        TTestIndPower().solve_power(
            effect_size=effect,
            nobs1=None,
            alpha=alpha,
            power=power,
            ratio=1,
            alternative="two-sided",
        )
    )


def power_at_gap(gap, spread, n_per_arm, alpha=0.05):
    # Title: Power of one planned gap
    # Explanation: Chance the test sees this gap with the customers on hand.
    return float(
        TTestIndPower().power(
            effect_size=gap / spread,
            nobs1=n_per_arm,
            alpha=alpha,
            ratio=1,
            alternative="two-sided",
        )
    )
