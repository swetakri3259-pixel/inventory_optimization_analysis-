
import pandas as pd

# Load inventory data
df = pd.read_csv("inventory_data.csv")

# Calculate demand statistics
result = df.groupby("sku")["units_sold"].agg(
    avg_demand="mean",
    demand_std="std"
).reset_index()

# Calculate coefficient of variation
result["CV"] = (
    result["demand_std"] / result["avg_demand"]
).fillna(0)

# XYZ classification
def classify(cv):
    if cv <= 0.5:
        return "X"
    elif cv <= 1.0:
        return "Y"
    else:
        return "Z"

result["XYZ_Category"] = result["CV"].apply(classify)

# Save results
result.to_csv("xyz_analysis_results.csv", index=False)

print(result)
print("XYZ Analysis completed!")
