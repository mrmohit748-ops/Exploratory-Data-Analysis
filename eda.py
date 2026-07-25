# ===========================================
# CodeAlpha - Task 2
# Exploratory Data Analysis (EDA)
# Dataset: Netflix Movies & TV Shows
# ===========================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# Chart Style
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (14, 10)

# Load Dataset
df = pd.read_csv("dataset/netflix_titles.csv")

print("="*60)
print("NETFLIX DATASET LOADED SUCCESSFULLY")
print("="*60)

# Display First 5 Rows
print("\nFirst 5 Rows:")
print(df.head())

# Shape of Dataset
print("\nDataset Shape:")
print(df.shape)

# Dataset Information
print("\nDataset Information:")
print(df.info())

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate Values
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Statistical Summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

# ========== VISUALIZATIONS ==========
print("\n" + "="*60)
print("GENERATING VISUALIZATIONS...")
print("="*60)

# Create figure with subplots
fig = plt.figure(figsize=(16, 12))

# 1. Movies vs TV Shows
ax1 = plt.subplot(2, 3, 1)
type_counts = df['type'].value_counts()
colors = ['#E50914', '#221f1f']
ax1.pie(type_counts, labels=type_counts.index, autopct='%1.1f%%', colors=colors, startangle=90)
ax1.set_title('Content Type Distribution (Movies vs TV Shows)', fontsize=12, fontweight='bold')

# 2. Top 10 Countries
ax2 = plt.subplot(2, 3, 2)
countries = df['country'].str.split(',').explode()
countries = countries.str.strip()
top_countries = countries.value_counts().head(10)
ax2.barh(range(len(top_countries)), top_countries.values, color='#E50914')
ax2.set_yticks(range(len(top_countries)))
ax2.set_yticklabels(top_countries.index)
ax2.set_xlabel('Count', fontweight='bold')
ax2.set_title('Top 10 Countries Producing Content', fontsize=12, fontweight='bold')
ax2.invert_yaxis()

# 3. Content by Rating
ax3 = plt.subplot(2, 3, 3)
rating_counts = df['rating'].value_counts().head(10)
ax3.bar(range(len(rating_counts)), rating_counts.values, color='#E50914')
ax3.set_xticks(range(len(rating_counts)))
ax3.set_xticklabels(rating_counts.index, rotation=45, ha='right')
ax3.set_ylabel('Count', fontweight='bold')
ax3.set_title('Top 10 Ratings on Netflix', fontsize=12, fontweight='bold')

# 4. Release Year Trend
ax4 = plt.subplot(2, 3, 4)
year_counts = df['release_year'].value_counts().sort_index()
ax4.plot(year_counts.index, year_counts.values, linewidth=2, color='#E50914', marker='o', markersize=4)
ax4.set_xlabel('Release Year', fontweight='bold')
ax4.set_ylabel('Number of Titles', fontweight='bold')
ax4.set_title('Content Released by Year', fontsize=12, fontweight='bold')
ax4.grid(True, alpha=0.3)

# 5. Movies vs TV Shows by Year
ax5 = plt.subplot(2, 3, 5)
movies_by_year = df[df['type'] == 'Movie'].groupby('release_year').size()
tv_by_year = df[df['type'] == 'TV Show'].groupby('release_year').size()
ax5.plot(movies_by_year.index, movies_by_year.values, label='Movies', linewidth=2, color='#E50914')
ax5.plot(tv_by_year.index, tv_by_year.values, label='TV Shows', linewidth=2, color='#564d4d')
ax5.set_xlabel('Release Year', fontweight='bold')
ax5.set_ylabel('Count', fontweight='bold')
ax5.set_title('Movies vs TV Shows Over Time', fontsize=12, fontweight='bold')
ax5.legend()
ax5.grid(True, alpha=0.3)

# 6. Missing Data Visualization
ax6 = plt.subplot(2, 3, 6)
missing_data = df.isnull().sum()
missing_data = missing_data[missing_data > 0].sort_values(ascending=True)
ax6.barh(range(len(missing_data)), missing_data.values, color='#E50914')
ax6.set_yticks(range(len(missing_data)))
ax6.set_yticklabels(missing_data.index)
ax6.set_xlabel('Number of Missing Values', fontweight='bold')
ax6.set_title('Missing Data by Column', fontsize=12, fontweight='bold')

plt.tight_layout()
plt.savefig('output/netflix_eda_analysis.png', dpi=300, bbox_inches='tight')
print("\n✅ Visualization saved: output/netflix_eda_analysis.png")
plt.show()

# ========== DETAILED ANALYSIS ==========
print("\n" + "="*60)
print("DETAILED ANALYSIS")
print("="*60)

print("\n📊 CONTENT TYPE BREAKDOWN:")
print(df['type'].value_counts())
print(f"\nPercentage - Movies: {(type_counts['Movie']/len(df)*100):.1f}%, TV Shows: {(type_counts['TV Show']/len(df)*100):.1f}%")

print("\n🌍 TOP 15 COUNTRIES:")
print(countries.value_counts().head(15))

print("\n⭐ RATING DISTRIBUTION:")
print(df['rating'].value_counts())

print("\n📅 RELEASE YEAR RANGE:")
print(f"From: {df['release_year'].min()} To: {df['release_year'].max()}")

print("\n🎬 GENRES (Top 15):")
genres = df['listed_in'].str.split(',').explode()
genres = genres.str.strip()
print(genres.value_counts().head(15))

print("\n" + "="*60)
print("✅ ANALYSIS COMPLETE!")
print("="*60)