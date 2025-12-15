import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
file_path = 'D:/zooper/jumbo_attach.xlsx.xls'
df = pd.read_excel(file_path)

# --- 1. Data Preparation and Reshaping ---
months = ['Dec', 'Nov', 'Oct', 'Sep', 'Aug'] # Assuming Dec is most recent
df_melted = df.melt(id_vars=['Branch', 'Store_Name'], 
                    value_vars=months, 
                    var_name='Month', 
                    value_name='Attach_Percent')

# Convert 'Month' to a categorical type with a specific order for correct plotting
month_order = ['Aug', 'Sep', 'Oct', 'Nov', 'Dec'] 
df_melted['Month'] = pd.Categorical(df_melted['Month'], categories=month_order, ordered=True)

# --- 2. Month-wise attach % trend (Already done, keeping for context in script) ---
monthly_trend = df_melted.groupby('Month')['Attach_Percent'].mean().reset_index()
plt.figure(figsize=(10, 6))
sns.lineplot(x='Month', y='Attach_Percent', data=monthly_trend, marker='o')
plt.title('Month-wise Attach % Trend')
plt.xlabel('Month')
plt.ylabel('Average Attach %')
plt.grid(True)
plt.tight_layout()
plt.savefig('month_wise_attach_trend.png')
plt.close() # Close plot to prevent display issues

# --- 3. Branch-wise attach % comparison ---
branch_comparison = df_melted.groupby('Branch')['Attach_Percent'].mean().reset_index().sort_values(by='Attach_Percent', ascending=False)
print("\nBranch-wise Attach % Comparison (Average across all months):")
print(branch_comparison)

# Plotting the branch-wise comparison
plt.figure(figsize=(12, 7))
sns.barplot(x='Attach_Percent', y='Branch', data=branch_comparison)
plt.title('Branch-wise Average Attach % Comparison')
plt.xlabel('Average Attach %')
plt.ylabel('Branch')
plt.grid(axis='x')
plt.tight_layout()
plt.savefig('branch_wise_attach_comparison.png')
plt.close()

# --- 4. Store-wise attach % analysis & Identify top/bottom performing stores ---
store_performance = df_melted.groupby(['Branch', 'Store_Name'])['Attach_Percent'].mean().reset_index().sort_values(by='Attach_Percent', ascending=False)
print("\nStore-wise Average Attach % Performance:")
print(store_performance.head())

# Identify top and bottom N stores (e.g., top 10 and bottom 10)
N = 10
top_stores = store_performance.head(N)
bottom_stores = store_performance.tail(N)

print(f"\nTop {N} Performing Stores (Average Attach %):")
print(top_stores)
print(f"\nBottom {N} Performing Stores (Average Attach %):")
print(bottom_stores)

# Plotting distribution of store performance
plt.figure(figsize=(10, 6))
sns.histplot(store_performance['Attach_Percent'], bins=20, kde=True)
plt.title('Distribution of Store Average Attach %')
plt.xlabel('Average Attach %')
plt.ylabel('Number of Stores')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('store_performance_distribution.png')
plt.close()

# --- 5. Categorize stores based on attach % ---
# Define thresholds for categorization
# These thresholds can be adjusted based on business knowledge
bins = [0, 0.10, 0.20, 0.30, 0.40, 1.0] # Example bins
labels = ['Very Low', 'Low', 'Medium', 'High', 'Very High']
store_performance['Attach_Category'] = pd.cut(store_performance['Attach_Percent'], bins=bins, labels=labels, right=False)

print("\nStore Performance with Categories:")
print(store_performance.head())

# Count stores in each category
category_counts = store_performance['Attach_Category'].value_counts().sort_index()
print("\nNumber of Stores per Attach % Category:")
print(category_counts)

# Plotting category distribution
plt.figure(figsize=(10, 6))
sns.countplot(x='Attach_Category', data=store_performance, order=labels)
plt.title('Distribution of Stores by Attach % Category')
plt.xlabel('Attach % Category')
plt.ylabel('Number of Stores')
plt.grid(axis='y')
plt.tight_layout()
plt.savefig('store_category_distribution.png')
plt.close()

print("\nAnalysis complete. Plots and key insights are generated.")
print("Generated plots: month_wise_attach_trend.png, branch_wise_attach_comparison.png, store_performance_distribution.png, store_category_distribution.png")