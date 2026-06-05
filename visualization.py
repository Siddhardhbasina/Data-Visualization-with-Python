import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/sales_data.csv")

print("Dataset:")
print(df)

# ----------------------------
# Bar Chart
# ----------------------------
plt.figure(figsize=(8,5))
plt.bar(df["Month"], df["Sales"])
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(axis='y')

# ----------------------------
# Line Chart
# ----------------------------
plt.figure(figsize=(8,5))
plt.plot(df["Month"], df["Profit"], marker='o')
plt.title("Monthly Profit Trend")
plt.xlabel("Month")
plt.ylabel("Profit")
plt.grid(True)

# ----------------------------
# Scatter Plot
# ----------------------------
plt.figure(figsize=(8,5))
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.grid(True)

plt.show()

# Interpretation
print("\nInsights:")
print("1. Sales generally increase over time.")
print("2. Profit follows a similar upward trend.")
print("3. Higher sales are associated with higher profits.")