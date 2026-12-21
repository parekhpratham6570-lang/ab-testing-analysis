import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.stats.proportion import proportions_ztest, proportion_confint

# 1. Load the dataset
df = pd.read_csv("ab_test.csv")
print("Original shape:", df.shape)
print(df.head())

# 2. Remove mismatched rows and duplicate users
mismatched = df[
    ((df["con_treat"] == "control") & (df["page"] != "old_page")) |
    ((df["con_treat"] == "treatment") & (df["page"] != "new_page"))
]
df_clean = df.drop(mismatched.index)
df_clean = df_clean.drop_duplicates(subset="id", keep="first")
print("\nMismatched rows removed:", len(mismatched))
print("Clean shape:", df_clean.shape)

# 3. Create summary table
summary = df_clean.groupby("con_treat")["converted"].agg(["count", "sum", "mean"])
summary.columns = ["Total_Users", "Conversions", "Conversion_Rate"]
print("\n--- Summary Table ---")
print(summary)

# 4. Run Two-Proportion Z-Test
control = df_clean[df_clean["con_treat"] == "control"]["converted"]
treatment = df_clean[df_clean["con_treat"] == "treatment"]["converted"]

conversions = [treatment.sum(), control.sum()]
n_obs = [treatment.count(), control.count()]

z_stat, p_val = proportions_ztest(count=conversions, nobs=n_obs)
(lower_trt, lower_ctrl), (upper_trt, upper_ctrl) = proportion_confint(
    count=conversions, nobs=n_obs, alpha=0.05
)

print(f"\nZ-statistic: {z_stat:.4f}")
print(f"P-value: {p_val:.4f}")
print(f"Control 95% CI:   [{lower_ctrl:.4f}, {upper_ctrl:.4f}]")
print(f"Treatment 95% CI: [{lower_trt:.4f}, {upper_trt:.4f}]")

# Print business decision based on p-value
if p_val < 0.05:
    print("\nDecision: Reject H0 -> Statistically significant difference!")
else:
    print("\nDecision: Fail to reject H0 -> No statistically significant difference.")

# 5. Save and display the chart
plt.figure(figsize=(7, 5))
sns.set_style("whitegrid")
ax = sns.barplot(
    x=summary.index,
    y=summary["Conversion_Rate"] * 100,
    hue=summary.index,
    palette=["#1B365D", "#4A90D9"],
    legend=False
)

# Add percentage labels on top of each bar
for p in ax.patches:
    ax.annotate(f"{p.get_height():.2f}%", (p.get_x() + p.get_width() / 2., p.get_height()),
                ha="center", va="bottom", fontsize=11, fontweight="bold", xytext=(0, 5),
                textcoords="offset points")

plt.title("A/B Test: Conversion Rate Comparison", fontsize=13, fontweight="bold")
plt.xlabel("Experiment Group")
plt.ylabel("Conversion Rate (%)")
plt.ylim(0, 15)
plt.tight_layout()
plt.savefig("ab_test_results.png", dpi=300)
plt.show()