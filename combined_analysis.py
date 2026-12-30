import pandas as pd

# Load ABC and XYZ results
abc = pd.read_csv("abc_analysis_results.csv")
xyz = pd.read_csv("xyz_analysis_results.csv")

# Combine both analyses using SKU
df = pd.merge(
    abc[["sku", "ABC_Category"]],
    xyz[["sku", "XYZ_Category"]],
    on="sku"
)

# Create combined category
df["ABC_XYZ_Category"] = (
    df["ABC_Category"] + df["XYZ_Category"]
)

# Save combined results
df.to_csv("combined_analysis_results.csv", index=False)

print(df)
print("ABC-XYZ Combined Analysis completed!")