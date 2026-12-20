# Name: Your Name | Roll No: Your RollNo | Unit: 5 | Question: 5.2
# Multi-Chart Student Performance Report
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

np.random.seed(42)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
df = pd.DataFrame(np.random.randint(30, 100, size=(25, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, 26)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5
df["Grade"] = pd.cut(df["Percentage"], [0, 40, 60, 75, 90, 100.1],
                     labels=["F", "D", "C", "B", "A"], right=False)
print(df.head(), "\n")
averages = df[subjects].mean()
print(averages.round(2), "\n")
print(df["Grade"].value_counts())

# (a) Bar chart
fig, ax = plt.subplots(figsize=(8, 5))
colors = plt.cm.viridis(np.linspace(0.15, 0.85, len(subjects)))
bars = ax.bar(subjects, averages, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5, f"{b.get_height():.1f}", ha="center")
ax.set(title="Average Marks per Subject", xlabel="Subject", ylabel="Average marks", ylim=(0, 100))
ax.grid(axis="y", linestyle="--", alpha=0.5); ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (b) Pie chart
gc = df["Grade"].value_counts()
gc = gc[gc > 0]
explode = [0.1 if g == gc.idxmax() else 0 for g in gc.index]
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(gc, labels=gc.index, autopct="%1.1f%%", explode=explode, shadow=True, startangle=90,
       colors=plt.cm.Set2.colors)
ax.set_title("Grade Distribution"); ax.legend(title="Grade", loc="upper left")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight"); plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#e67e22", edgecolor="black", label="Students")
ax.set(title="Distribution of Overall Percentages", xlabel="Percentage", ylabel="Number of students")
ax.grid(linestyle="--", alpha=0.5); ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight"); plt.close(fig)
df.to_csv("students_data.csv", index=False)
print("\nSaved bar_chart.png, pie_chart.png, histogram.png")
