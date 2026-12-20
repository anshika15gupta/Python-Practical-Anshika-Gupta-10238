# Name: Anshika Gupta | Roll No: RU-25-10238 | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report (Pandas + Matplotlib)
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25
df = pd.DataFrame(np.random.randint(35, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i+1:02d}" for i in range(n)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5

def grade(p):
    return "A" if p >= 85 else "B" if p >= 70 else "C" if p >= 60 else "D" if p >= 50 else "F"
df["Grade"] = df["Percentage"].apply(grade)
print(df.head())
avg = df[subjects].mean()
print("\nSubject averages:\n", avg.round(2))

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg, color=["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"], label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average Marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")

# (b) Pie chart
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()
explode = [0.1 if g == counts.idxmax() else 0 for g in counts.index]
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grade", loc="upper right")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentage", xlabel="Percentage", ylabel="Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
print("Saved: bar_chart.png, pie_chart.png, histogram.png")
