"""
Document your data decisions and create filtered dataset
"""

import pandas as pd

# Load data
incidents_df = pd.read_csv('Correct User Descriptions.csv')

# Decision 1: Minimum examples per category
MIN_EXAMPLES = 10

# Decision 2: Categories to include
category_counts = incidents_df['Category'].value_counts()
selected_categories = category_counts[category_counts >= MIN_EXAMPLES].index.tolist()

print(f"Selected categories ({len(selected_categories)}):")
for cat in selected_categories:
    count = category_counts[cat]
    print(f"  - {cat}: {count} examples")

# Create filtered dataset
filtered_df = incidents_df[incidents_df['Category'].isin(selected_categories)].copy()

print(f"\nOriginal dataset: {len(incidents_df)} examples")
print(f"Filtered dataset: {len(filtered_df)} examples")
print(f"Retained: {len(filtered_df)/len(incidents_df)*100:.1f}% of data")

# Save filtered data
filtered_df.to_csv('filtered_incidents.csv', index=False)
print("\nSaved filtered data to 'filtered_incidents.csv'")