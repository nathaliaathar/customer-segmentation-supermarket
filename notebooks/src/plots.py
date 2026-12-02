from html import escape

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

AGE = "Age"
INCOME = "Annual Income (k$)"
SCORE = "Spending Score (1-100)"
GENDER = "Gender"
CLUSTER = "cluster"
GENDER_GAP = 10

# Tab10 colors, in cluster order, with a light card background for each one.
CARD_COLORS = (
    ("#1f77b4", "#f4f7fb"),
    ("#ff7f0e", "#fff4ec"),
    ("#2ca02c", "#f3faf6"),
    ("#d62728", "#fdf4f4"),
    ("#9467bd", "#f7f4fb"),
    ("#8c564b", "#f7f4f1"),
    ("#e377c2", "#fdf2f8"),
    ("#7f7f7f", "#f5f5f5"),
    ("#bcbd22", "#f8f8ee"),
    ("#17becf", "#f0fbfc"),
)

COUNT_WORDS = {
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
}


def cluster_profile_markdown(customers):
    # Title: Build the cluster profile cards
    # Explanation: Describe each group from its age, income, score, and gender.
    file_average = _file_average(customers)
    profiles = _profiles(customers, file_average)
    cards = "".join(_card(profile) for profile in profiles)
    grid = (
        '<div style="display:grid;grid-template-columns:repeat(3, minmax(0, 1fr));'
        'gap:12px;align-items:stretch;">'
        f"{cards}</div>"
    )
    return (
        "The number in each box is the **average customer** in that group. "
        "Income is annual, in thousands of dollars. The score runs from 1 to 100.\n\n"
        "⬆️ above the file average · ⬇️ below the file average\n\n"
        f"The file average is **age {file_average['age']}**, "
        f"**income ${file_average['income']}k**, "
        f"**spending score {file_average['score']}**"
        + (
            f", and **{file_average['women']}% women**."
            if file_average.get("women") is not None
            else "."
        )
        + "\n\n"
        f"{grid}\n\n"
        f"{_closing(profiles)}"
    )


def _profiles(customers, file_average):
    # Title: Measure each cluster
    # Explanation: Store the headcount, the averages, and the gender mix.
    raw_average = _file_average(customers, rounded=False)
    grouped = (
        customers.groupby(CLUSTER, sort=True)[[AGE, INCOME, SCORE]]
        .agg(["count", "mean"])
    )
    rows = []
    for cluster_id, row in grouped.iterrows():
        age = float(row[(AGE, "mean")])
        income = float(row[(INCOME, "mean")])
        score = float(row[(SCORE, "mean")])
        profile = {
            "id": int(cluster_id),
            "count": int(row[(AGE, "count")]),
            "age": age,
            "income": income,
            "score": score,
            "age_label": int(round(age)),
            "income_label": int(round(income)),
            "score_label": int(round(score)),
            "baseline": file_average,
        }
        women, men = _gender_percent(customers[customers[CLUSTER] == cluster_id])
        profile["women_label"] = None if women is None else int(round(women))
        profile["men_label"] = None if men is None else int(round(men))
        profile["flags"] = _flags(profile, raw_average)
        profile["name"] = _name(profile["flags"])
        rows.append(profile)
    for profile in rows:
        profile["insight"] = f"{_insight(profile, rows)} {_gender_sentence(profile)}"
    return rows


def _file_average(customers, rounded=True):
    # Title: Average the whole file
    # Explanation: This is the line each cluster is compared with.
    age = float(customers[AGE].mean())
    income = float(customers[INCOME].mean())
    score = float(customers[SCORE].mean())
    women, men = _gender_percent(customers)
    if not rounded:
        return {"age": age, "income": income, "score": score, "women": women, "men": men}
    return {
        "age": int(round(age)),
        "income": int(round(income)),
        "score": int(round(score)),
        "women": None if women is None else int(round(women)),
        "men": None if men is None else int(round(men)),
    }


def _gender_percent(customers):
    # Title: Measure the gender mix
    # Explanation: Find the share of women and men in this group.
    if GENDER not in customers.columns or customers.empty:
        return None, None
    share = customers[GENDER].value_counts(normalize=True).mul(100)
    return float(share.get("Female", 0.0)), float(share.get("Male", 0.0))


def _gender_sentence(profile):
    # Title: Write the gender insight
    # Explanation: Say whether the mix is far enough from the file to matter.
    women = profile.get("women_label")
    men = profile.get("men_label")
    file_women = profile["baseline"].get("women")
    file_men = profile["baseline"].get("men")
    if women is None or file_women is None:
        return ""
    if women >= file_women + GENDER_GAP:
        return (
            f"Women are {women}% of this cluster, against {file_women}% in the file. "
            "The message can speak to them first. The offer stays the same."
        )
    if women <= file_women - GENDER_GAP:
        return (
            f"Men are {men}% of this cluster, against {file_men}% in the file. "
            "The message can speak to them first. The offer stays the same."
        )
    return (
        f"Women are {women}% and men are {men}%, close to the file. "
        "Gender is not a reason for a different offer."
    )


def _flags(profile, average):
    # Title: Mark each metric high or low
    # Explanation: Compare the cluster with the file, using a clear gap.
    return {
        "older": profile["age"] >= average["age"] + 8,
        "younger": profile["age"] <= average["age"] - 8,
        "rich": profile["income"] >= average["income"] + 15,
        "poor": profile["income"] <= average["income"] - 20,
        "keen": profile["score"] >= average["score"] + 15,
        "quiet": profile["score"] <= average["score"] - 15,
    }


def _name(flags):
    # Title: Name the typical customer
    # Explanation: Turn the high and low marks into a short group name.
    if flags["rich"] and flags["quiet"]:
        return "the priority"
    if flags["rich"] and flags["keen"]:
        return "protect"
    if flags["poor"] and flags["keen"]:
        if flags["younger"]:
            return "young and keen, small wallet"
        return "keen, small wallet"
    if flags["poor"] and flags["quiet"]:
        return "low priority"
    if flags["younger"] and not flags["rich"] and not flags["poor"]:
        return "the younger middle"
    if flags["older"] and not flags["rich"] and not flags["poor"]:
        return "the older middle"
    if flags["younger"]:
        return "the younger shopper"
    if flags["older"]:
        return "the older shopper"
    if flags["rich"]:
        return "high income"
    if flags["poor"]:
        return "small wallet"
    if flags["keen"]:
        return "high spending"
    if flags["quiet"]:
        return "low spending"
    return "the middle"


def _insight(profile, profiles):
    # Title: Write the cluster insight
    # Explanation: Say who the offer is for, using the other groups when needed.
    flags = profile["flags"]
    priority = _first(profiles, lambda item: item["flags"]["rich"] and item["flags"]["quiet"])
    protect = _first(profiles, lambda item: item["flags"]["rich"] and item["flags"]["keen"])
    older = _first(profiles, lambda item: item["name"] == "the older middle")

    if flags["rich"] and flags["keen"]:
        if priority is None:
            return (
                "High income and a high score. Hypothesis: a discount here buys spend the file already shows. "
                "Hold this group out of the first test."
            )
        return (
            "High income and a high score. Hypothesis: a discount here buys spend the file already shows. "
            f"Hold them out of the first test written for Cluster {priority['id']}. "
            "Whether they would take a discount is still open."
        )
    if flags["rich"] and flags["quiet"]:
        if protect is None:
            return (
                "High income and a low score. Hypothesis: some offer could raise their spend. "
                "A discount is one candidate to test, not a need this file has shown."
            )
        return (
            "High income and a low score, against the high scorers at the same income. "
            "Hypothesis: some offer could raise their spend. A discount is one candidate, not a proven need."
        )
    if flags["poor"] and flags["keen"]:
        if flags["younger"]:
            return (
                "A young customer with a high score and a small income. "
                "Hypothesis: a lower price fits this wallet. A discount is not ruled out. Neither idea has been tested."
            )
        return (
            "A high score on a small income. Hypothesis: a lower price fits this wallet. "
            "A discount is not ruled out, and neither offer is tested."
        )
    if flags["poor"] and flags["quiet"]:
        return (
            "A small income and a low score. Hypothesis: a light, low-cost offer is enough. "
            "They are not the first test."
        )
    if profile["name"] == "the younger middle" and older is not None:
        gap = int(round(older["age"] - profile["age"]))
        return (
            f"Same middle score as Cluster {older['id']}, about {gap} years younger. "
            "Hypothesis: one standard offer fits both. A deeper discount is a separate test."
        )
    if profile["name"] == "the older middle":
        if profile["income_label"] < profile["baseline"]["income"]:
            return (
                "A settled shopper with a middle score and income under the file average. "
                "Hypothesis: one standard offer fits. A deeper discount is a separate test."
            )
        return (
            "A settled shopper with a middle income and a middle score. "
            "Hypothesis: one standard offer fits. A deeper discount is a separate test."
        )
    return _fallback_insight(profile)


def _fallback_insight(profile):
    # Title: Describe an unnamed group
    # Explanation: Cover a pattern the named groups do not already use.
    flags = profile["flags"]
    if flags["older"]:
        who = "An older shopper"
    elif flags["younger"]:
        who = "A younger shopper"
    else:
        who = "A shopper near the average age"
    if flags["rich"]:
        wallet = "a high income"
    elif flags["poor"]:
        wallet = "a small income"
    else:
        wallet = "a middle income"
    if flags["keen"]:
        spend = "a high score"
    elif flags["quiet"]:
        spend = "a low score"
    else:
        spend = "a middle score"
    return f"{who} with {wallet} and {spend}. Read this card against the file average before writing the offer."


def _closing(profiles):
    # Title: Summarize the split
    # Explanation: State how the middle and high income break into groups.
    older = _first(profiles, lambda item: item["name"] == "the older middle")
    younger = _first(profiles, lambda item: item["name"] == "the younger middle")
    protect = _first(profiles, lambda item: item["flags"]["rich"] and item["flags"]["keen"])
    priority = _first(profiles, lambda item: item["flags"]["rich"] and item["flags"]["quiet"])
    count_word = COUNT_WORDS.get(len(profiles), str(len(profiles)))
    sentences = [f"**What the {count_word} groups add to the earlier briefing.**"]
    if older is not None and younger is not None:
        sentences.append(
            "The middle of the market is not one person. It splits into an older shopper "
            f"(Cluster {older['id']}) and a younger one (Cluster {younger['id']})."
        )
    if protect is not None and priority is not None:
        sentences.append(
            "High income still splits in two: protect "
            f"Cluster {protect['id']}, and design the offer for Cluster {priority['id']}."
        )
    if len(sentences) == 1:
        sentences.append(
            "Each card is the average customer in that group, set against the whole file."
        )
    sentences.append(_gender_closing(profiles))
    return " ".join(sentence for sentence in sentences if sentence)


def _gender_closing(profiles):
    # Title: Summarize the gender mix
    # Explanation: Name only the clusters whose mix is far from the file.
    tilts = []
    for profile in profiles:
        women = profile.get("women_label")
        file_women = profile["baseline"].get("women")
        if women is None or file_women is None:
            continue
        if women >= file_women + GENDER_GAP:
            tilts.append(f"Cluster {profile['id']} has more women ({women}%)")
        elif women <= file_women - GENDER_GAP:
            tilts.append(f"Cluster {profile['id']} has more men ({profile['men_label']}%)")
    if not tilts:
        return "The gender mix stays close to the file in every cluster, so the offer does not split by gender."
    if len(tilts) == 1:
        detail = tilts[0]
    else:
        detail = ", ".join(tilts[:-1]) + ", and " + tilts[-1]
    return f"Gender shifts the mix, and the offer stays the same: {detail}."


def _card(profile):
    # Title: Draw one profile card
    # Explanation: Place the cluster color, the averages, and the insight in one box.
    color, background = CARD_COLORS[profile["id"] % len(CARD_COLORS)]
    lines = [
        ("Age:", f"{profile['age_label']} {_arrow(profile, 'age')}"),
        ("Annual income:", f"${profile['income_label']}k {_arrow(profile, 'income')}"),
        ("Spending score:", f"{profile['score_label']} {_arrow(profile, 'score')}"),
        ("Gender:", _gender_line(profile)),
    ]
    items = "".join(
        f"<li><strong>{escape(label)}</strong> {escape(value)}</li>"
        for label, value in lines
    )
    people = "customer" if profile["count"] == 1 else "customers"
    title = (
        f"Cluster {profile['id']} · {profile['count']} {people} · {profile['name']}"
    )
    return (
        f'<div style="background:{background};border-left:5px solid {color};'
        'padding:12px 14px;height:100%;box-sizing:border-box;">'
        f"<strong>{escape(title)}</strong>"
        f"<ul>{items}<li>{escape(profile['insight'])}</li></ul>"
        "</div>"
    )


def _gender_line(profile):
    # Title: Format the gender share
    # Explanation: Show women and men against the share in the whole file.
    women = profile.get("women_label")
    men = profile.get("men_label")
    if women is None:
        return "not recorded"
    file_women = profile["baseline"]["women"]
    file_men = profile["baseline"]["men"]
    return (
        f"{women}% women{_share_arrow(women, file_women)} · "
        f"{men}% men{_share_arrow(men, file_men)}"
    )


def _share_arrow(value, baseline):
    # Title: Arrow a gender share
    # Explanation: Mark a gap of at least ten points from the file.
    if value >= baseline + GENDER_GAP:
        return " ⬆️"
    if value <= baseline - GENDER_GAP:
        return " ⬇️"
    return ""


def _arrow(profile, metric):
    # Title: Choose the up or down arrow
    # Explanation: Compare the number on the card with the file average.
    baseline = profile["baseline"][metric]
    value = profile[f"{metric}_label"]
    if value > baseline:
        return "⬆️"
    if value < baseline:
        return "⬇️"
    return "•"


def _first(profiles, test):
    # Title: Find the first matching cluster
    # Explanation: Look up a group the insight or the closing needs to name.
    for profile in profiles:
        if test(profile):
            return profile
    return None


def cluster_scatter_3d(customers, pipeline):
    # Title: Plot the clusters in 3D
    # Explanation: Show the offer groups in original units, with a center you can turn.
    import plotly.graph_objects as go

    profiles = _profiles(customers, _file_average(customers))
    centers = _centers_in_original_units(pipeline)
    figure = go.Figure()
    for profile in profiles:
        color = CARD_COLORS[profile["id"] % len(CARD_COLORS)][0]
        members = customers[customers[CLUSTER] == profile["id"]]
        label = f"Cluster {profile['id']} · {profile['name']}"
        figure.add_trace(
            go.Scatter3d(
                x=members[INCOME],
                y=members[SCORE],
                z=members[AGE],
                mode="markers",
                name=label,
                legendgroup=label,
                marker={"size": 5, "color": color, "opacity": 0.9},
                customdata=members[GENDER] if GENDER in members.columns else None,
                hovertemplate=(
                    f"{label}<br>"
                    "Income: %{x:.0f}k<br>"
                    "Score: %{y:.0f}<br>"
                    "Age: %{z:.0f}<br>"
                    "Gender: %{customdata}<extra></extra>"
                ),
            )
        )
        center = centers[profile["id"]]
        figure.add_trace(
            go.Scatter3d(
                x=[center[INCOME]],
                y=[center[SCORE]],
                z=[center[AGE]],
                mode="markers",
                name=f"Center {profile['id']}",
                legendgroup=label,
                showlegend=False,
                marker={"size": 8, "color": color, "symbol": "diamond", "line": {"color": "black", "width": 2}},
                hovertemplate=(
                    f"Center of cluster {profile['id']}<br>"
                    "Income: %{x:.0f}k<br>"
                    "Score: %{y:.0f}<br>"
                    "Age: %{z:.0f}<extra></extra>"
                ),
            )
        )
    figure.update_layout(
        title=(
            "Drag to turn the chart. Income and score set the offer. Age is the height."
            "<br><sup>Each diamond is the cluster center, put back into the original units.</sup>"
        ),
        scene={
            "xaxis_title": "Annual income (k$)",
            "yaxis_title": "Spending score (1-100)",
            "zaxis_title": "Age",
            "aspectmode": "cube",
            "bgcolor": "white",
            "camera": {"eye": {"x": 1.55, "y": -1.55, "z": 0.85}},
        },
        legend={"title": "Cluster", "yanchor": "top", "y": 0.98, "x": 1.02},
        paper_bgcolor="white",
        margin={"l": 0, "r": 0, "t": 70, "b": 0},
        width=960,
        height=680,
    )
    return figure


def _centers_in_original_units(pipeline):
    # Title: Put the centers back into original units
    # Explanation: Undo scaling, and undo PCA when the pipeline used it.
    names = list(pipeline["preprocessing"].get_feature_names_out())
    numeric_idx = [i for i, name in enumerate(names) if name.startswith("stdscaler__")]
    scaler = pipeline["preprocessing"].named_transformers_["stdscaler"]
    centers = pipeline["clustering"].cluster_centers_
    if "pca" in pipeline.named_steps:
        centers = pipeline["pca"].inverse_transform(centers)
    restored = scaler.inverse_transform(centers[:, numeric_idx])
    columns = list(scaler.feature_names_in_)
    return {
        cluster_id: dict(zip(columns, row))
        for cluster_id, row in enumerate(restored)
    }


def _images_dir():
    # Title: Find the image folder
    # Explanation: Save charts next to the report, from either import path.
    try:
        from config import IMAGES_DIR
    except ImportError:
        from src.config import IMAGES_DIR
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    return IMAGES_DIR


def plot_numeric_distributions(customers):
    # Title: Plot each numeric distribution
    # Explanation: Use a histogram for the shape and a boxplot for the tails.
    numeric_columns = [AGE, INCOME, SCORE]
    sns.set_theme(style="whitegrid", context="notebook")
    fig, axes = plt.subplots(2, 3, figsize=(12, 6))
    for index, column in enumerate(numeric_columns):
        sns.histplot(data=customers, x=column, bins=15, ax=axes[0, index], color="#24527a")
        sns.boxplot(data=customers, x=column, ax=axes[1, index], color="#24527a")
        axes[0, index].set_title(column)
        axes[1, index].set_xlabel(column)
    fig.suptitle("Age, income, and spending score")
    fig.tight_layout()
    fig.savefig(_images_dir() / "numeric_distributions.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_numeric_by_gender(customers):
    # Title: Plot each number by gender
    # Explanation: The top row is the shape, and each box splits that column by gender.
    numeric_columns = [AGE, INCOME, SCORE]
    sns.set_theme(style="whitegrid", context="notebook")
    fig, axes = plt.subplots(2, 3, figsize=(12, 6))
    for index, column in enumerate(numeric_columns):
        sns.histplot(data=customers, x=column, bins=15, ax=axes[0, index], color="#24527a")
        sns.boxplot(
            data=customers,
            x=GENDER,
            y=column,
            hue=GENDER,
            order=["Female", "Male"],
            hue_order=["Female", "Male"],
            palette={"Female": "#c44900", "Male": "#24527a"},
            ax=axes[1, index],
            legend=False,
        )
        axes[0, index].set_title(column)
        axes[1, index].set_xlabel("")
        axes[1, index].set_ylabel(column)
    fig.suptitle("Age, income, and spending score, with boxplots by gender")
    fig.tight_layout()
    fig.savefig(_images_dir() / "gender_boxplots.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_correlation_heatmap(correlations):
    # Title: Plot the correlation heatmap
    # Explanation: Show whether income and spending score move together.
    fig, ax = plt.subplots(figsize=(5.8, 4.6))
    sns.heatmap(
        correlations,
        annot=True,
        cmap="RdBu_r",
        center=0,
        vmin=-1,
        vmax=1,
        ax=ax,
    )
    ax.set_title("Correlation of age, income, and spending score")
    fig.tight_layout()
    fig.savefig(_images_dir() / "correlations.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_gender_pairplot(customers):
    # Title: Plot every pair of numbers by gender
    # Explanation: Check whether women and men form separate clouds.
    grid = sns.pairplot(customers, hue=GENDER, diag_kind="kde")
    plt.show()
    return grid


def plot_income_score_groups(customers, group_order, palette, cuts):
    # Title: Plot income against spending score
    # Explanation: Color the corners so the priority group is easy to see.
    fig, ax = plt.subplots(figsize=(8.2, 6))
    sns.scatterplot(
        data=customers,
        x=INCOME,
        y=SCORE,
        hue="group",
        hue_order=group_order,
        palette=palette,
        ax=ax,
        s=46,
    )
    ax.axvline(cuts["low_income"], color="#888888", linestyle="--", linewidth=0.8)
    ax.axvline(cuts["high_income"], color="#888888", linestyle="--", linewidth=0.8)
    ax.axhline(cuts["low_score"], color="#888888", linestyle="--", linewidth=0.8)
    ax.axhline(cuts["high_score"], color="#888888", linestyle="--", linewidth=0.8)
    ax.set_title("Income does not decide the spending score")
    ax.legend(title="Group", bbox_to_anchor=(1.02, 1), loc="upper left", frameon=False)
    fig.tight_layout()
    fig.savefig(_images_dir() / "income_vs_spending.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_group_value_shares(summary, group_order):
    # Title: Plot headcount against score mass
    # Explanation: Show that a large group is not the same as a valuable group.
    plot_frame = summary.reset_index().melt(
        id_vars="group",
        value_vars=["share_of_customers", "share_of_score"],
        var_name="measure",
        value_name="share",
    )
    plot_frame["measure"] = plot_frame["measure"].map(
        {
            "share_of_customers": "Share of customers",
            "share_of_score": "Share of spending score",
        }
    )
    fig, ax = plt.subplots(figsize=(8.4, 4.6))
    sns.barplot(
        data=plot_frame,
        y="group",
        x="share",
        hue="measure",
        order=group_order,
        hue_order=["Share of customers", "Share of spending score"],
        palette=["#24527a", "#c44900"],
        ax=ax,
    )
    ax.set_xlabel("Share")
    ax.set_ylabel("")
    ax.set_xlim(0, 0.55)
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda value, _position: f"{value:.0%}"))
    ax.set_title("Headcount is not the same as spending-score mass")
    ax.legend(title="", frameon=False)
    fig.tight_layout()
    fig.savefig(_images_dir() / "group_shares.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_k_selection(elbow, silhouette, chosen_k):
    # Title: Plot elbow and silhouette
    # Explanation: Mark the chosen number of groups on both charts.
    fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(15, 5), tight_layout=True)
    sns.lineplot(x=list(elbow), y=list(elbow.values()), marker="o", ax=axs[0])
    axs[0].set_xlabel("Number of groups (k)")
    axs[0].set_ylabel("Inertia (lower is tighter)")
    axs[0].set_title("Elbow: extra groups keep tightening the fit")
    sns.lineplot(x=list(silhouette), y=list(silhouette.values()), marker="o", ax=axs[1])
    axs[1].set_xlabel("Number of groups (k)")
    axs[1].set_ylabel("Silhouette (higher is cleaner)")
    axs[1].set_title("Silhouette on the scaled columns, peak at the chosen k")
    axs[1].set_ylim(0, 0.5)
    for ax in axs:
        ax.axvline(chosen_k, color="gray", linestyle="--", linewidth=1)
    fig.savefig(_images_dir() / "k_selection.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_cluster_boxplots(customers):
    # Title: Compare the groups on each number
    # Explanation: Show age, income, and spending score for each group.
    numeric_columns = [AGE, INCOME, SCORE]
    fig, axs = plt.subplots(nrows=1, ncols=3, figsize=(16, 5))
    legend_handles = None
    legend_labels = None
    for ax, col in zip(axs, numeric_columns):
        sns.boxplot(
            data=customers,
            x=CLUSTER,
            y=col,
            hue=CLUSTER,
            ax=ax,
            palette="tab10",
        )
        ax.set_xlabel("Cluster")
        if legend_handles is None:
            legend_handles, legend_labels = ax.get_legend_handles_labels()
        ax.legend_.remove()
    fig.tight_layout(rect=(0, 0, 1, 0.86))
    fig.legend(
        legend_handles,
        legend_labels,
        loc="upper center",
        bbox_to_anchor=(0.5, 0.98),
        ncol=len(legend_labels),
        frameon=False,
        title="Cluster",
    )
    fig.savefig(_images_dir() / "cluster_boxplots.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_resample_agreement(scores):
    # Title: Plot agreement across resamples
    # Explanation: Show how often a new draw recovers the same groups.
    fig, ax = plt.subplots(figsize=(7.4, 4.2))
    sns.histplot(scores, bins=np.linspace(0.5, 1.0, 21), ax=ax, color="#24527a")
    ax.axvline(0.8, color="#c44900", linestyle="--", linewidth=1.2)
    ax.set_xlim(0.5, 1.01)
    ax.set_xlabel("Agreement with the full-file groups (adjusted Rand index)")
    ax.set_ylabel("Resamples")
    ax.set_title("Same groups on a resampled file")
    fig.tight_layout()
    fig.savefig(_images_dir() / "resample_agreement.png", dpi=150, bbox_inches="tight")
    plt.show()


def plot_cluster_pairplot(customers):
    # Title: Plot every pair of numbers by group
    # Explanation: Check that the groups separate on the original columns.
    columns = [AGE, INCOME, SCORE, CLUSTER]
    grid = sns.pairplot(customers[columns], hue=CLUSTER, diag_kind="kde", palette="tab10")
    plt.show()
    return grid
