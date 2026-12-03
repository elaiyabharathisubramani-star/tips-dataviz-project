"""
Project 02 - Data Visualization with Matplotlib & Seaborn
Dataset: seaborn's built-in "tips" dataset

Four questions this notebook answers:
  1. How are total bills distributed?
  2. Do tips differ by day of the week?
  3. Does a bigger bill mean a bigger tip?
  4. Which numeric columns move together?
"""

import seaborn as sns
import matplotlib.pyplot as plt

# ---- Load data -------------------------------------------------------
tips = sns.load_dataset("tips")

# ---- Style: custom palette, colour-blind friendly ---------------------
sns.set_theme(style="whitegrid", palette="crest")

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

# 1) Histogram - distribution of total bill
sns.histplot(tips["total_bill"], bins=20, color="#2c6e91", ax=axes[0, 0])
axes[0, 0].set(
    title="Most bills fall between $10 and $25",
    xlabel="Total bill ($)",
    ylabel="Number of visits",
)

# 2) Box plot - tips by day
sns.boxplot(data=tips, x="day", y="tip", hue="day", legend=False, ax=axes[0, 1])
axes[0, 1].set(
    title="Saturday tips show the widest spread",
    xlabel="Day of week",
    ylabel="Tip ($)",
)

# 3) Scatter plot - bill vs tip, coloured by time of day (meaningful colour)
sns.scatterplot(
    data=tips, x="total_bill", y="tip", hue="time", style="time", ax=axes[1, 0]
)
axes[1, 0].set(
    title="Bigger bills bring bigger tips",
    xlabel="Total bill ($)",
    ylabel="Tip ($)",
)

# 4) Correlation heatmap
corr = tips.select_dtypes("number").corr()
sns.heatmap(corr, annot=True, fmt=".2f", cmap="crest", ax=axes[1, 1])
axes[1, 1].set_title("Correlation between numeric columns")

plt.tight_layout()
plt.savefig("tips_overview.png", dpi=150)
print("Saved tips_overview.png")

# ---- Written takeaways -------------------------------------------------
takeaways = """
Takeaways
---------
1. Histogram: Most bills are between $10 and $25, with a long tail of
   larger checks above $40 - the distribution is right-skewed.
2. Box plot: Tips are similar across weekdays, but Saturday has the
   widest spread and the highest outliers, suggesting bigger group
   dinners on weekends.
3. Scatter plot: There is a clear positive relationship - as the total
   bill goes up, the tip goes up too. Dinner-time visits (orange) tend
   to cluster at higher bill amounts than lunch visits.
4. Heatmap: total_bill and tip are the most strongly correlated numeric
   columns (~0.68). Party size also correlates with total_bill (~0.60),
   which makes sense - larger groups order more food.
"""
print(takeaways)

with open("takeaways.txt", "w") as f:
    f.write(takeaways)
