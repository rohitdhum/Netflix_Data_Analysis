# 🎬 Netflix Data Analysis Dashboard

**Developed by Rohit Navin Dhumal**

## 📌 Project Overview

The Netflix Data Analysis Dashboard is a Python-based data analytics project developed using Pandas, Streamlit, and Plotly.

The project focuses on analyzing Netflix movies and TV shows to identify content distribution, country-wise production trends, release patterns, content ratings, and popular genres.

An interactive Streamlit dashboard allows users to explore the dataset through visualizations, analytical summaries, and downloadable reports.

## 🎯 Project Objectives

- Clean and prepare the Netflix dataset.
- Analyze the distribution of Movies and TV Shows.
- Identify the top 10 countries producing Netflix content.
- Analyze content release trends by year.
- Explore content ratings and popular genres.
- Generate meaningful business insights and reports.

## 🚀 Project Tasks & Features

### Task 1: Netflix Data Cleaning & Preparation
- Load Netflix dataset using Pandas.
- Handle missing values.
- Remove duplicate records.
- Clean whitespace and standardize text columns.
- Convert date and release year columns into appropriate data types.
- Download the cleaned dataset as a CSV file.

### Task 2: Content Type Analysis Dashboard
- Analyze Movies and TV Shows distribution.
- Calculate content percentages.
- Visualize content distribution using bar and pie charts.

### Task 3: Country-Wise Netflix Content Analysis
- Analyze country-wise content distribution.
- Identify the top 10 content-producing countries.
- Visualize country rankings using horizontal bar charts.

### Task 4: Trend Analysis by Release Year
- Analyze Netflix content releases by year.
- Compare yearly Movies and TV Shows releases.
- Visualize release trends using interactive line charts.

### Task 5: Content Rating & Genre Analysis
- Analyze Netflix content ratings.
- Identify the top 15 popular genres.
- Compare content ratings across Movies and TV Shows.
- Visualize rating distribution using bar charts and heatmaps.

### Task 6: Netflix Business Insights Report
- Calculate total Netflix titles.
- Identify Movies and TV Shows percentages.
- Find the leading content-producing country.
- Identify the most common genre and content rating.
- Determine the peak release year.
- Generate and download a business insights report.

## 🛠️ Technologies Used

| Technology                           Purpose 

| Python                               Programming Language 
| Pandas                               Data Cleaning and Analysis  
| Streamlit                            Interactive Dashboard 
| Plotly                               Interactive Data Visualization 
| Matplotlib                           Data Visualization Library 
| Seaborn                              Statistical Data Visualization 
| Pathlib                              File Path Management 

## 📂 Project Structure

```text
Netflix-Data-Analysis/
│
├── Netflix_Data_Analysis.py
├── Dataset.csv
├── requirements.txt
├── README.md
│
└── Netflix_Cleaned_Dataset.csv
    (Generated after downloading)
```

## ⚙️ Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/your-username/Netflix-Data-Analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Netflix_Data_Analysis
```

### Step 3: Install Required Libraries

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application

```bash
streamlit run app.py
```

### Step 5: Open the Dashboard

Open the local URL displayed in your terminal:

```text
http://localhost:8501
```

## 📊 Dashboard Features

- Interactive data analysis dashboard.
- CSV dataset upload functionality.
- Dataset preview and information.
- Missing values and duplicate record analysis.
- Interactive charts and visualizations.
- Business insights and analytical summaries.
- Downloadable cleaned dataset.
- Downloadable business insights report.

## 📁 Dataset Information

The project uses a Netflix titles dataset containing information about:

- Show ID
- Content Type
- Title
- Director
- Country
- Date Added
- Release Year
- Rating
- Duration
- Genre

**Note:** The dataset should be placed in the project root directory as `Dataset.csv`. Alternatively, users can upload a CSV file through the dashboard.

## 💡 Key Learning Outcomes

- Practical experience with Python and Pandas.
- Data cleaning and preprocessing techniques.
- Exploratory Data Analysis (EDA).
- Data visualization and interpretation.
- Building interactive dashboards using Streamlit.
- Extracting business insights from real-world datasets.

## 👨‍💻 Author

**Rohit Navin Dhumal**