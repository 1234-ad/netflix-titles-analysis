# 📺 Netflix Titles Dataset - Exploratory Analysis & Insights

## 🎯 Objective
Explore Netflix media content data to identify viewing trends, content types, and popular countries through comprehensive data analysis and visualization.

## 📊 Dataset
- **Source**: [Netflix Titles Dataset (Kaggle)](https://www.kaggle.com/datasets/shivamb/netflix-shows)
- **Content**: Movies and TV Shows available on Netflix
- **Features**: Title, Director, Cast, Country, Release Year, Rating, Duration, Genre, and more

## 🧠 Key Learning Outcomes
- Work with date/time data manipulation
- Clean and parse multi-label columns
- Extract year-wise content trends
- Apply groupby, value_counts, and visualization techniques
- Feature engineering for deeper insights

## 📋 Project Structure

```
netflix-titles-analysis/
├── README.md
├── requirements.txt
├── netflix_analysis.ipynb
├── data/
│   └── netflix_titles.csv
├── visualizations/
│   ├── content_type_distribution.png
│   ├── content_per_year.png
│   ├── top_genres.png
│   ├── country_heatmap.png
│   └── trend_prediction.png
└── insights/
    └── summary.md
```

## 🔍 Analysis Components

### 1. Data Understanding & Cleaning
- Convert `date_added` to datetime format
- Handle missing values in director, cast, country
- Create derived features: `release_decade`, `is_movie`

### 2. Feature Engineering
- Extract `release_year` from date columns
- Categorize `content_type` (Movie vs TV Show)
- Identify top 5 countries by content volume
- Parse multi-value columns (genres, countries)

### 3. Visualizations & Insights
- **Pie Chart**: Movie vs TV Show distribution
- **Line Plot**: Content released per year (trend analysis)
- **Bar Plot**: Top 10 genres on Netflix
- **Heatmap**: Country vs content volume matrix
- **Bonus**: Trend prediction for next 2 years

### 4. Key Insights
- Content growth patterns over decades
- Genre popularity and evolution
- Geographic content distribution
- Movie vs TV Show trends
- Future content predictions

## 🚀 Getting Started

### Prerequisites
```bash
pip install -r requirements.txt
```

### Running the Analysis
1. Clone the repository:
```bash
git clone https://github.com/1234-ad/netflix-titles-analysis.git
cd netflix-titles-analysis
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download the dataset from Kaggle and place it in the `data/` folder

4. Open and run the Jupyter notebook:
```bash
jupyter notebook netflix_analysis.ipynb
```

## 📈 Key Findings

### Content Type Distribution
- Movies dominate Netflix's catalog
- TV Shows show steady growth in recent years

### Temporal Trends
- Significant content addition spike post-2015
- Peak content production in 2019-2020

### Geographic Insights
- United States leads in content production
- Growing international content diversity
- India and UK are major contributors

### Genre Analysis
- International Movies and Dramas are most popular
- Documentaries show consistent presence
- Stand-up Comedy gaining traction

## 🔮 Future Predictions
Based on historical trends (2015-2021), the model predicts:
- Continued growth in TV Show production
- Increased focus on international content
- Documentary and limited series expansion

## 📦 Dependencies
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn
- jupyter

## 👨‍💻 Author
Created as part of data analysis learning project

## 📄 License
MIT License - Feel free to use and modify

## 🙏 Acknowledgments
- Dataset provided by Kaggle
- Netflix for the rich content catalog
- Data science community for inspiration

---

**⭐ If you find this analysis helpful, please star the repository!**
