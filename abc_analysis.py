import pandas as pd

# Load inventory data
df = pd.read_csv("inventory_recommendations.csv")

# Calculate annual consumption value
df["annual_consumption_value"] = (
    df["avg_daily_demand"] * 365 * df["unit_cost"]
)

# Sort products by value
df = df.sort_values(
    by="annual_consumption_value",
    ascending=False
)

# Calculate cumulative percentage
total = df["annual_consumption_value"].sum()

df["cumulative_percentage"] = (
    df["annual_consumption_value"].cumsum()
    / total * 100
)

# ABC classification
def classify(value):
    if value <= 80:
        return "A"
    elif value <= 95:
        return "B"
    else:
        return "C"

df["ABC_Category"] = df["cumulative_percentage"].apply(classify)

# Save results
df.to_csv("abc_analysis_results.csv", index=False)

print(df[[
    "sku",
    "product",
    "annual_consumption_value",
    "cumulative_percentage",
    "ABC_Category"
]])

print("ABC Analysis completed!")