import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ── Load dataset ──────────────────────────────────────────────
df = pd.read_excel("car_evaluation.xlsx")

# ── Rename columns ────────────────────────────────────────────
df.columns = ["buying", "maint", "doors", "persons", "lug_boot", "safety", "class"]

# ── Data cleaning ─────────────────────────────────────────────
# Replace '5more' with 5 and '2' with 3 in doors column
df["doors"] = df["doors"].replace({"5more": 5, "2": 3})

# ── Value counts analysis ─────────────────────────────────────
print("=== Doors Distribution ===")
print(df["doors"].value_counts())
print()

print("=== Class Distribution ===")
print(df["class"].value_counts())
print()

print("=== Safety Distribution ===")
print(df["safety"].value_counts())
print()

# ── Visualization 1: Pie chart — Doors distribution ──────────
plt.figure(figsize=(8, 6))
df["doors"].value_counts().plot.pie(autopct="%1.1f%%", startangle=90)
plt.title("Distribution of Number of Doors")
plt.ylabel("")
plt.tight_layout()
plt.show()

# ── Visualization 2: Countplot — Class evaluation ────────────
plt.figure(figsize=(8, 6))
sns.countplot(data=df, x="class", order=df["class"].value_counts().index)
plt.title("Car Evaluation Class Distribution")
plt.xlabel("Class")
plt.ylabel("Count")
plt.tight_layout()
plt.show()

# ── Visualization 3: Heatmap — Class vs Safety ───────────────
plt.figure(figsize=(8, 6))
ct = pd.crosstab(df["class"], df["safety"])
sns.heatmap(ct, annot=True, fmt="d", cmap="YlOrRd")
plt.title("Heatmap: Class vs Safety")
plt.tight_layout()
plt.show()

# ── Visualization 4: Subplots — Persons / Buying / Safety ────
fig, axes = plt.subplots(1, 3, figsize=(18, 5))

sns.countplot(data=df, x="persons", ax=axes[0])
axes[0].set_title("Distribution of Persons")

sns.countplot(data=df, x="buying", ax=axes[1])
axes[1].set_title("Distribution of Buying Price")

sns.countplot(data=df, x="safety", ax=axes[2])
axes[2].set_title("Distribution of Safety Rating")

plt.tight_layout()
plt.show()
