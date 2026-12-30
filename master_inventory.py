import pandas as pd

# Load all analysis files
inventory = pd.read_csv("inventory_recommendations.csv")
abc = pd.read_csv("abc_analysis_results.csv")
xyz = pd.read_csv("xyz_analysis_results.csv")

# Combine inventory and ABC data
df = pd.merge(inventory, abc, on="sku")

# Combine XYZ data
df = pd.merge(df, xyz, on="sku")

# Create combined category
df["ABC_XYZ_Category"] = (
    df["ABC_Category"] + df["XYZ_Category"]
)

# Save master dataset
df.to_csv("master_inventory_dashboard.csv", index=False)

print(df)
print("Master Dataset Created Successfully!")