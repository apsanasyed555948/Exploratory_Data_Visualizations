import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

print("===== EXPLORATORY DATA VISUALIZATIONS =====")

# Create output folder
os.makedirs("charts", exist_ok=True)

# 1. Create sample dataset
data = {
    "Age": [22, 25, 23, 30, 28, 35, 26, 32, 24, 29],
    "Salary": [25000, 30000, 28000, 45000, 40000,
               55000, 32000, 50000, 27000, 42000],
    "Experience": [1, 2, 1, 5, 4, 8, 3, 7, 2, 5],
    "Performance": [70, 75, 72, 85, 82, 95, 78, 90, 74, 88]
}

df = pd.DataFrame(data)

print("\n1. Dataset")
print(df)

# 2. Correlation heatmap
print("\n2. Creating Correlation Heatmap")

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.title("Feature Correlation Heatmap")
plt.tight_layout()
plt.savefig("charts/correlation_heatmap.png")
plt.close()

# 3. Salary distribution curve
print("3. Creating Distribution Curve")

plt.figure(figsize=(8, 5))
sns.histplot(df["Salary"], kde=True)
plt.title("Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/salary_distribution.png")
plt.close()

# 4. Age vs Salary scatter plot
print("4. Creating Scatter Plot")

plt.figure(figsize=(8, 5))
sns.scatterplot(x="Age", y="Salary", data=df)
plt.title("Age vs Salary")
plt.tight_layout()
plt.savefig("charts/age_salary_scatter.png")
plt.close()

# 5. Experience vs Performance
print("5. Creating Feature Relationship Plot")

plt.figure(figsize=(8, 5))
sns.regplot(x="Experience", y="Performance", data=df)
plt.title("Experience vs Performance")
plt.tight_layout()
plt.savefig("charts/experience_performance.png")
plt.close()

# 6. Pair plot
print("6. Creating Pair Plot")

sns.pairplot(df)
plt.savefig("charts/pair_plot.png")
plt.close()

print("\nAll charts saved successfully in the charts folder!")
print("\n===== PROJECT COMPLETED SUCCESSFULLY =====")