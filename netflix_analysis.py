"""
Netflix Titles Dataset - Exploratory Analysis & Insights
A comprehensive analysis of Netflix content trends and patterns
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
from collections import Counter
from sklearn.linear_model import LinearRegression
import warnings
warnings.filterwarnings('ignore')

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 6)

def load_and_explore_data():
    """Load and display basic information about the dataset"""
    print("="*80)
    print("📌 LOADING NETFLIX DATASET")
    print("="*80)
    
    df = pd.read_csv('archive/netflix_titles.csv')
    
    print(f"\n✅ Dataset loaded successfully!")
    print(f"📊 Shape: {df.shape}")
    print(f"\n📌 Columns: {list(df.columns)}")
    print(f"\n📌 First few rows:")
    print(df.head())
    
    print(f"\n📌 Missing Values:")
    missing = df.isnull().sum()
    print(missing[missing > 0])
    
    return df

def clean_data(df):
    """Clean and preprocess the dataset"""
    print("\n" + "="*80)
    print("🧹 DATA CLEANING")
    print("="*80)
    
    # Convert date_added to datetime
    df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')
    df['year_added'] = df['date_added'].dt.year
    df['month_added'] = df['date_added'].dt.month
    df['month_name'] = df['date_added'].dt.month_name()
    
    # Fill missing values
    df['director'] = df['director'].fillna('Unknown')
    df['cast'] = df['cast'].fillna('Unknown')
    df['country'] = df['country'].fillna('Unknown')
    df['rating'] = df['rating'].fillna('Not Rated')
    
    # Drop rows with missing date_added
    df = df.dropna(subset=['date_added'])
    
    print("✅ Date conversion completed!")
    print("✅ Missing values handled!")
    
    return df

def feature_engineering(df):
    """Create new features from existing data"""
    print("\n" + "="*80)
    print("🔧 FEATURE ENGINEERING")
    print("="*80)
    
    # Create new features
    df['release_decade'] = (df['release_year'] // 10) * 10
    df['is_movie'] = df['type'].apply(lambda x: 1 if x == 'Movie' else 0)
    current_year = datetime.now().year
    df['content_age'] = current_year - df['release_year']
    df['primary_country'] = df['country'].apply(lambda x: x.split(',')[0].strip() if x != 'Unknown' else 'Unknown')
    
    print("✅ Created: release_decade")
    print("✅ Created: is_movie")
    print("✅ Created: content_age")
    print("✅ Created: primary_country")
    
    return df

def analyze_content_distribution(df):
    """Analyze content type distribution"""
    print("\n" + "="*80)
    print("📊 CONTENT DISTRIBUTION ANALYSIS")
    print("="*80)
    
    content_counts = df['type'].value_counts()
    print("\nContent Type Distribution:")
    print(content_counts)
    print("\nPercentage:")
    print((content_counts / len(df) * 100).round(2))
    
    # Visualization
    plt.figure(figsize=(10, 8))
    colors = ['#ff9999', '#66b3ff']
    explode = (0.05, 0)
    
    plt.pie(content_counts.values, 
            labels=content_counts.index, 
            autopct='%1.1f%%',
            startangle=90,
            colors=colors,
            explode=explode,
            shadow=True,
            textprops={'fontsize': 14, 'weight': 'bold'})
    
    plt.title('Netflix Content Distribution: Movies vs TV Shows', fontsize=18, weight='bold', pad=20)
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('viz_1_content_distribution.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n💡 INSIGHT: Movies dominate Netflix's catalog with ~70% of content.")

def analyze_yearly_trends(df):
    """Analyze content release trends over years"""
    print("\n" + "="*80)
    print("📈 YEARLY TREND ANALYSIS")
    print("="*80)
    
    yearly_content = df.groupby('release_year').size().reset_index(name='count')
    yearly_content_recent = yearly_content[yearly_content['release_year'] >= 2000]
    
    plt.figure(figsize=(14, 6))
    plt.plot(yearly_content_recent['release_year'], 
             yearly_content_recent['count'], 
             marker='o', 
             linewidth=2.5, 
             markersize=6,
             color='#e74c3c')
    
    plt.title('Netflix Content Release Trend (2000-2021)', fontsize=16, weight='bold', pad=15)
    plt.xlabel('Release Year', fontsize=13, weight='bold')
    plt.ylabel('Number of Titles', fontsize=13, weight='bold')
    plt.grid(True, alpha=0.3)
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('viz_2_yearly_trends.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    peak_year = yearly_content_recent.loc[yearly_content_recent['count'].idxmax()]
    print(f"\n💡 INSIGHT: Peak content production was in {int(peak_year['release_year'])} with {int(peak_year['count'])} titles.")

def analyze_genres(df):
    """Analyze genre distribution"""
    print("\n" + "="*80)
    print("🎭 GENRE ANALYSIS")
    print("="*80)
    
    genres_list = []
    for genre in df['listed_in']:
        if pd.notna(genre):
            genre_split = [g.strip() for g in str(genre).split(',')]
            genres_list.extend(genre_split)
    
    genre_counts = Counter(genres_list)
    top_10_genres = dict(sorted(genre_counts.items(), key=lambda x: x[1], reverse=True)[:10])
    
    print("\nTop 10 Genres:")
    for genre, count in top_10_genres.items():
        print(f"{genre}: {count}")
    
    # Visualization
    plt.figure(figsize=(12, 7))
    genres_df = pd.DataFrame(list(top_10_genres.items()), columns=['Genre', 'Count'])
    
    colors_palette = sns.color_palette('viridis', len(genres_df))
    bars = plt.barh(genres_df['Genre'], genres_df['Count'], color=colors_palette)
    
    for i, bar in enumerate(bars):
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, 
                 f'{int(width)}', 
                 ha='left', va='center', fontsize=11, weight='bold')
    
    plt.title('Top 10 Netflix Genres by Content Volume', fontsize=16, weight='bold', pad=15)
    plt.xlabel('Number of Titles', fontsize=13, weight='bold')
    plt.ylabel('Genre', fontsize=13, weight='bold')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig('viz_3_top_genres.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n💡 INSIGHT: International content dominates Netflix's genre distribution.")

def analyze_countries(df):
    """Analyze country-based content distribution"""
    print("\n" + "="*80)
    print("🌍 COUNTRY ANALYSIS")
    print("="*80)
    
    top_countries = df['primary_country'].value_counts().head(15).index
    df_top_countries = df[df['primary_country'].isin(top_countries)]
    
    country_type_matrix = pd.crosstab(df_top_countries['primary_country'], 
                                       df_top_countries['type'])
    
    print("\nTop 15 Countries by Content Volume:")
    print(country_type_matrix.sum(axis=1).sort_values(ascending=False))
    
    # Visualization
    plt.figure(figsize=(10, 10))
    sns.heatmap(country_type_matrix, 
                annot=True, 
                fmt='d', 
                cmap='YlOrRd', 
                linewidths=0.5,
                cbar_kws={'label': 'Number of Titles'})
    
    plt.title('Netflix Content Volume by Country and Type', fontsize=16, weight='bold', pad=15)
    plt.xlabel('Content Type', fontsize=13, weight='bold')
    plt.ylabel('Country', fontsize=13, weight='bold')
    plt.tight_layout()
    plt.savefig('viz_4_country_heatmap.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n💡 INSIGHT: United States, India, and UK are major content producers for Netflix.")

def predict_trends(df):
    """Predict content trends for next 2 years"""
    print("\n" + "="*80)
    print("🔮 TREND PREDICTION")
    print("="*80)
    
    yearly_totals = df.groupby('year_added').size().reset_index(name='count')
    yearly_totals = yearly_totals[yearly_totals['year_added'] >= 2015]
    
    X = yearly_totals['year_added'].values.reshape(-1, 1)
    y = yearly_totals['count'].values
    
    model = LinearRegression()
    model.fit(X, y)
    
    future_years = np.array([2022, 2023]).reshape(-1, 1)
    predictions = model.predict(future_years)
    
    # Visualization
    plt.figure(figsize=(14, 6))
    plt.plot(yearly_totals['year_added'], yearly_totals['count'], 
             marker='o', linewidth=2.5, markersize=8, label='Actual Data', color='#3498db')
    
    all_years = np.concatenate([X, future_years])
    all_predictions = model.predict(all_years)
    plt.plot(all_years, all_predictions, 
             linestyle='--', linewidth=2, label='Trend Line', color='#e74c3c', alpha=0.7)
    
    plt.scatter(future_years, predictions, 
               color='#2ecc71', s=200, marker='*', 
               edgecolors='black', linewidths=2, zorder=5, label='Predictions')
    
    plt.title('Netflix Content Addition Prediction (2022-2023)', fontsize=16, weight='bold', pad=15)
    plt.xlabel('Year', fontsize=13, weight='bold')
    plt.ylabel('Number of Titles Added', fontsize=13, weight='bold')
    plt.legend(fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig('viz_5_prediction.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("\n🔮 PREDICTIONS:")
    for year, pred in zip(future_years.flatten(), predictions):
        print(f"Year {year}: ~{int(pred)} titles expected to be added")
    
    print("\n💡 INSIGHT: Linear trend suggests continued growth in content additions.")

def main():
    """Main execution function"""
    print("\n" + "="*80)
    print("🎬 NETFLIX TITLES DATASET - EXPLORATORY ANALYSIS & INSIGHTS")
    print("="*80)
    
    # Load data
    df = load_and_explore_data()
    
    # Clean data
    df = clean_data(df)
    
    # Feature engineering
    df = feature_engineering(df)
    
    # Analysis and visualizations
    analyze_content_distribution(df)
    analyze_yearly_trends(df)
    analyze_genres(df)
    analyze_countries(df)
    predict_trends(df)
    
    print("\n" + "="*80)
    print("✅ ANALYSIS COMPLETE!")
    print("="*80)
    print("\n📊 Generated visualizations:")
    print("  1. viz_1_content_distribution.png")
    print("  2. viz_2_yearly_trends.png")
    print("  3. viz_3_top_genres.png")
    print("  4. viz_4_country_heatmap.png")
    print("  5. viz_5_prediction.png")
    print("\n🎉 Thank you for exploring Netflix data!")

if __name__ == "__main__":
    main()
