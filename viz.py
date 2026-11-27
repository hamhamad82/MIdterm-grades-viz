import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# Read the extracted data
df = pd.read_csv('midterm_scores.csv')
scores = df['MidTerm_Score']

# Set up the figure
plt.figure(figsize=(12, 6)) # Made it slightly wider so the 31 bars aren't cramped

# Create the histogram (1 bin per grade)
# bins=range(0, 32) means bins are [0, 1, 2, ... 31], so each bar is exactly 1 integer wide.
plt.hist(scores, bins=range(0, 32), edgecolor='black', align='left',
         color='#4C72B0', alpha=0.85)

# Add Mean and Median lines
mean_score = scores.mean()
median_score = scores.median()

plt.axvline(mean_score, color='red', linestyle='dashed', linewidth=2, label=f'Mean: {mean_score:.1f}')
plt.axvline(median_score, color='green', linestyle='dashed', linewidth=2, label=f'Median: {median_score:.1f}')

# Formatting
plt.title('Overall Midterm Grade Distribution', fontsize=16, fontweight='bold')
plt.xlabel('Score (out of 30)', fontsize=12)
plt.ylabel('Number of Students', fontsize=12)

# Force the X-axis to show every single number from 0 to 30
plt.xticks(range(0, 31)) 

plt.grid(axis='y', alpha=0.5, linestyle='--')
plt.legend()

plt.tight_layout()
# plt.show() # Commented out for the headless environment

# Save it
plt.savefig('midterm_distribution.png', dpi=300)
print("📊 Saved! Check your folder for 'midterm_distribution.png'")