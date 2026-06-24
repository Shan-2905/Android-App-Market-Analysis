# 📱 Android App Market Analysis & Insights Dashboard

## 📌 Project Overview

The Android App Market Analysis project focuses on exploring and analyzing Google Play Store application data to uncover meaningful insights about app performance, user preferences, ratings, installs, pricing models, and market trends.

Using Python for data cleaning and exploratory analysis and Power BI for interactive visualization, this project transforms raw app data into actionable business insights.

---

## 🎯 Objectives

* Analyze Android application market trends.
* Identify the most popular app categories.
* Understand app rating distributions.
* Compare Free and Paid applications.
* Explore installation patterns across categories.
* Analyze user review sentiments.
* Build an interactive Power BI dashboard for decision-making.

---

## 🛠 Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Power BI
* Git & GitHub

---

## 📂 Datasets Used

### Apps Dataset (apps.csv)

Contains information about Android applications:

* App Name
* Category
* Rating
* Reviews
* Size
* Installs
* Type
* Price
* Content Rating
* Genres

### Cleaned Apps Dataset (cleaned_apps.csv)

Processed version of the original dataset after:

* Removing duplicates
* Handling missing values
* Data type conversions
* Data standardization

### User Reviews Dataset (user_reviews.csv)

Contains user feedback information:

* App Name
* User Reviews
* Sentiment
* Sentiment Polarity
* Sentiment Subjectivity

---

## 🧹 Data Cleaning & Preprocessing

The following steps were performed:

* Removed duplicate applications
* Handled missing rating values
* Converted ratings into numeric format
* Standardized install counts
* Cleaned category information
* Prepared data for visualization and analysis

### Dataset Statistics

| Metric                | Value      |
| --------------------- | ---------- |
| Original Dataset Size | 9,659 Apps |
| Cleaned Dataset Size  | 8,196 Apps |
| Average Rating        | 4.17       |
| Categories            | 33         |

---

## 📊 Exploratory Data Analysis

Several visualizations were generated to understand the dataset:

### Category Distribution

* Identifies the most popular app categories.

### Rating Distribution

* Shows how ratings are distributed among applications.

### Installs by Category

* Compares application installs across categories.

### Free vs Paid Applications

* Highlights the dominance of free apps in the market.

### Price Distribution

* Analyzes pricing trends of paid applications.

### Sentiment Analysis

* Examines positive, negative, and neutral user reviews.

---

## 📈 Key Insights

### Top Categories

| Category  | Apps  |
| --------- | ----- |
| FAMILY    | 1,608 |
| GAME      | 912   |
| TOOLS     | 718   |
| FINANCE   | 302   |
| LIFESTYLE | 301   |

### User Sentiment Distribution

| Sentiment | Count  |
| --------- | ------ |
| Positive  | 23,998 |
| Negative  | 8,271  |
| Neutral   | 5,163  |

### Major Findings

* Family is the largest app category on Google Play Store.
* Most applications available are free.
* Average application rating is 4.17.
* Positive reviews significantly outnumber negative reviews.
* High-rated applications generally attract more installs.
* User engagement is highest in Family and Game categories.

---

## 📊 Power BI Dashboard

An interactive dashboard was developed using Power BI.

### Dashboard Features

#### KPI Cards

* 📱 Total Apps
* ⭐ Average Rating
* 📂 Categories
* ⬇️ Total Installs

#### Visualizations

* Top Categories Analysis
* Installs by Category
* Free vs Paid Apps Distribution
* Content Rating Analysis
* Rating vs Installs Relationship
* Interactive Filters and Slicers

---

## 📸 Dashboard Preview

![Dashboard](images/dashboard.png)

---

## 📷 Generated Visualizations

### Category Distribution

![Category Distribution](images/category_distribution.png)

### Rating Distribution

![Rating Distribution](images/rating_distribution.png)

### Installs by Category

![Installs by Category](images/installs_by_category.png)

### Free vs Paid Apps

![Free vs Paid](images/free_vs_paid.png)

### Price Distribution

![Price Distribution](images/price_distribution.png)

### Sentiment Analysis

![Sentiment Analysis](images/sentiment_analysis.png)

---

## 📁 Project Structure

```text
Android-App-Market-Analysis/
│
├── dataset/
│   ├── apps.csv
│   ├── cleaned_apps.csv
│   └── user_reviews.csv
│
├── images/
│   ├── category_distribution.png
│   ├── dashboard.png
│   ├── free_vs_paid.png
│   ├── installs_by_category.png
│   ├── price_distribution.png
│   ├── rating_distribution.png
│   └── sentiment_analysis.png
│
├── powerbi/
│   └── Android App Market Analysis & Insights Dashboard.pbix
│
├── main.py
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

### Clone Repository

```bash
git clone https://github.com/Shan-2905/Android-App-Market-Analysis.git
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Analysis

```bash
python main.py
```

---

## 🚀 Future Enhancements

* Advanced Sentiment Analysis
* Machine Learning-based App Success Prediction
* Recommendation System
* Real-Time Data Integration
* Trend Forecasting Dashboard

---

## 👨‍💻 Author

**Santhosh D**

Data Analytics Intern

---

## 📜 Internship Project

This project was completed as part of the **Oasis Infobyte Data Analytics Internship Program** and demonstrates practical skills in:

* Data Cleaning
* Data Preprocessing
* Exploratory Data Analysis (EDA)
* Data Visualization
* Power BI Dashboard Development
* Business Intelligence Reporting
* Insight Generation
