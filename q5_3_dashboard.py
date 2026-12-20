# Name: Your Name | Roll No: Your RollNo | Unit: 5 | Question: 5.3
# Executive Business Analytics Dashboard (2x2 subplots)
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

np.random.seed(11)
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.linspace(200, 380, 12) + np.random.randint(-20, 20, 12)
expenses = np.linspace(150, 250, 12) + np.random.randint(-15, 15, 12)
ad_spend = np.random.randint(10, 60, 12)
profit = revenue - expenses + ad_spend * 0.5
df = pd.DataFrame({"Month": months, "Revenue": revenue, "Expenses": expenses,
                   "Profit": profit, "AdSpend": ad_spend})
categories = {"Electronics": 420, "Clothing": 310, "Grocery": 530, "Books": 150, "Toys": 220}
order_values = np.random.normal(500, 150, 400).clip(50)
print(df.round(1))

plt.style.use("seaborn-v0_8-whitegrid")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

ax = axes[0, 0]
ax.plot(df.Month, df.Revenue, marker="o", color="#2980b9", label="Revenue")
ax.plot(df.Month, df.Expenses, marker="s", color="#c0392b", linestyle="--", label="Expenses")
ax.set(title="Monthly Revenue vs Expenses", xlabel="Month", ylabel="Amount (K INR)"); ax.legend()

ax = axes[0, 1]
ax.scatter(df.AdSpend, df.Profit, s=90, c=df.Profit, cmap="viridis", edgecolor="k", label="Months")
m, c = np.polyfit(df.AdSpend, df.Profit, 1)
xs = np.linspace(df.AdSpend.min(), df.AdSpend.max(), 50)
ax.plot(xs, m * xs + c, "r--", label="Trend")
ax.set(title="Ad Spend vs Profit", xlabel="Ad spend (K INR)", ylabel="Profit (K INR)"); ax.legend()

ax = axes[1, 0]
bars = ax.bar(categories.keys(), categories.values(), color=plt.cm.Set2.colors[:5], label="Sales")
ax.bar_label(bars)
ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales (K INR)"); ax.legend()

ax = axes[1, 1]
ax.hist(order_values, bins=15, color="#8e44ad", edgecolor="white", label="Orders")
ax.xaxis.set_major_formatter(lambda x, p: f"Rs.{x:,.0f}")
ax.set(title="Order Value Distribution", xlabel="Order value", ylabel="Frequency"); ax.legend()

fig.suptitle("Executive Business Analytics Dashboard", fontsize=18, fontweight="bold")
fig.tight_layout(rect=[0, 0, 1, 0.96])
fig.savefig("dashboard.png", dpi=200)
print("Saved dashboard.png")
