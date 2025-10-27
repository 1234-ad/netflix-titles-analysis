# 📗 Netflix Titles Dataset – Exploratory Analysis & Insights

## 🎯 Project Objective
Explore Netflix media content data to identify viewing trends, content types, and popular countries through comprehensive data analysis and visualization.

---

## 📊 Project Overview

This project performs an in-depth exploratory data analysis (EDA) on the Netflix Titles dataset from Kaggle. The analysis covers:

- **Data Cleaning & Preprocessing**
- **Feature Engineering**
- **Statistical Analysis**
- **Data Visualization**
- **Trend Prediction**

---

## 🔗 Dataset

**Source:** [Netflix Titles Dataset (Kaggle)](https://www.kaggle.com/datasets/shivamb/netflix-shows)

**Dataset Details:**
- **Records:** 8,809+ titles
- **Columns:** 12 features including title, type, director, cast, country, release year, rating, duration, genre, and description
- **Time Range:** Content from 1925 to 2021

---

## 🧠 Key Learning Outcomes

Through this project, you will learn:

✅ Working with **date/time data** in pandas  
✅ Cleaning and parsing **multi-label columns** (countries, genres)  
✅ Extracting **year-wise content trends**  
✅ Using **groupby**, **value_counts**, and aggregation functions  
✅ Creating **professional visualizations** with matplotlib and seaborn  
✅ Building **simple predictive models** for trend forecasting  
✅ **Data storytelling** and insight interpretation  

---

## 📋 Project Task Flow

### 1️⃣ **Data Understanding & Cleaning**
- Convert `date_added` to datetime format
- Fill missing data in `director`, `cast`, and `country` columns
- Create new features: `release_decade`, `is_movie`, `content_age`

### 2️⃣ **Feature Engineering**
- Extract `release_year` from data
- Create `content_type` from `type` column (Movie/TV Show)
- Identify **top 5 countries** by content volume
- Parse multi-label genre data

### 3️⃣ **Visualization & Insights**
- **Pie Chart:** Movie vs TV Shows distribution
- **Line Plot:** Content released per year (trend analysis)
- **Bar Plot:** Top 10 genres on Netflix
- **Heatmap:** Country vs Content volume
- **Area Chart:** Content addition trend over time
- **Bar Chart:** Content rating distribution

### 4️⃣ **Deliverables**
✅ Jupyter notebook with complete analysis  
✅ 6+ clear and professional visualizations  
✅ Insight summary with "What does this mean?" interpretations  
✅ **BONUS:** Trend prediction for next 2 years using linear regression  

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Jupyter Notebook or JupyterLab

### Installation

1. **Clone or Download this repository:**
   ```bash
   git clone <repository-url>
   cd netflix-titles-analysis-main
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch Jupyter Notebook:**
   ```bash
   jupyter notebook
   ```

4. **Open the analysis notebook:**
   - Navigate to `netflix_analysis.ipynb`
   - Run all cells sequentially

---

## 📦 Project Structure

```
netflix-titles-analysis-main/
│
├── archive/
│   └── netflix_titles.csv          # Dataset file
│
├── netflix_analysis.ipynb           # Main analysis notebook
├── requirements.txt                 # Python dependencies
└── README.md                        # Project documentation
```

---

## 📊 Key Insights Discovered

### 🎬 Content Distribution
- **~70% Movies** vs **~30% TV Shows**
- Netflix focuses heavily on standalone movie content

### 📅 Temporal Trends
- **Massive expansion** from 2015-2020
- **Peak additions** around 2018-2019
- Content acquisition slowed post-2020

### 🌍 Geographic Insights
- **United States** leads in content production
- Strong presence from **India, UK, Japan, South Korea**
- International strategy reflects global expansion

### 🎭 Genre Preferences
- **International content** dominates the platform
- **Drama** and **Comedy** consistently popular
- Diverse genre mix for varied audiences

### 🔞 Content Ratings
- **TV-MA** and **TV-14** most common
- Primary target: **adult and young adult** audiences
- Family-friendly content well-represented

### 🔮 Future Outlook
- Linear trend suggests **continued growth**
- Expected **1500+ titles annually**
- Focus on **international** and **original content**

---

## 💡 Business Recommendations

1. **Maintain Movie Focus** while strategically expanding TV show offerings
2. **Invest in International Content** from emerging markets (India, South Korea, etc.)
3. **Balance Content Ratings** to capture all demographic segments
4. **Continue Original Productions** to differentiate from competitors
5. **Leverage Genre Diversity** to increase subscriber engagement and retention

---

## 🛠️ Technologies Used

- **Python 3.8+**
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Data visualization
- **Seaborn** - Statistical data visualization
- **Scikit-learn** - Machine learning (trend prediction)
- **Jupyter Notebook** - Interactive development environment

---

## 📈 Visualizations Preview

The notebook includes 6+ professional visualizations:

1. 🥧 **Pie Chart** - Content type distribution
2. 📈 **Line Plot** - Release year trends
3. 📊 **Bar Chart** - Top genres
4. 🔥 **Heatmap** - Country-type matrix
5. 📉 **Area Chart** - Addition trends
6. 📊 **Rating Distribution** - Content ratings
7. 🔮 **Prediction Plot** - Future trends (BONUS)

---

## 🎓 Educational Value

This project is perfect for:

- **Data Science Students** learning EDA techniques
- **Analysts** practicing data visualization
- **Business Intelligence** professionals
- **Python Learners** working with real-world datasets

---

## 📝 License

This project is for educational purposes. The dataset is sourced from Kaggle and follows their terms of use.

---

## 🤝 Contributing

Feel free to fork this project and add your own analysis or visualizations! Contributions are welcome.

---

## 📧 Contact

For questions or suggestions, please open an issue in this repository.

---

## 🙏 Acknowledgments

- **Kaggle** for providing the Netflix Titles dataset
- **Netflix** for the interesting data
- All contributors and data science community members

---

## ⭐ Show Your Support

If you found this project helpful, please give it a ⭐!

---

**Happy Data Analyzing! 📊🎉**
