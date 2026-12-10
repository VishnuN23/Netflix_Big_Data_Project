# Netflix Content Analytics Using Snowflake

## 1. Project Overview

This project analyses Netflix movies and TV shows using Snowflake, SQL, Python and Streamlit.

The main objective is to explore Netflix content, clean missing data, perform analytical queries and create an interactive dashboard.

## 2. Technologies Used

- **Snowflake:** Cloud data storage and data analysis.
- **SQL:** Data exploration and analytical queries.
- **Python (Snowpark):** Data cleaning and preparation.
- **Streamlit:** Interactive dashboard.
- **GitHub:** Project code and documentation.

## 3. Dataset

**Dataset:** Netflix Movies and TV Shows  
**Source:** Kaggle  
**File:** netflix_titles.csv

The dataset contains 8,807 records and 12 columns, including:

- show_id
- type
- title
- director
- cast
- country
- date_added
- release_year
- rating
- duration
- listed_in
- description

## 4. Project Workflow

1. Downloaded the Netflix dataset from Kaggle.
2. Uploaded the CSV file into Snowflake.
3. Created a database, schema and raw table.
4. Loaded 8,807 records into the raw table.
5. Created a Snowflake Notebook using Snowpark Python.
6. Explored the dataset and checked missing values.
7. Replaced missing values with "Unknown".
8. Removed duplicate records using show_id.
9. Saved the cleaned data into a new Snowflake table.
10. Performed analytical SQL queries.
11. Created an interactive Streamlit dashboard.

## 5. Data Cleaning

Data cleaning was performed using Snowpark Python.

- Checked the dataset structure.
- Identified missing values.
- Replaced missing values with "Unknown".
- Removed duplicate records using show_id.
- Saved the cleaned dataset as NETFLIX_TITLES_CLEANED.

## 6. SQL Analysis

Three analytical questions were explored:

1. How many Movies and TV Shows are available on Netflix?
2. Which countries have the highest number of titles?
3. How many Netflix titles were released in each year?

## 7. Dashboard

An interactive Streamlit dashboard was created with:

- Total titles metric.
- Movies count.
- Movies vs TV Shows bar chart.
- Titles by release year chart.
- Top 10 countries chart.
- Country selection filter.
- Netflix dataset preview.

## 8. Project Result

The project successfully loaded and cleaned 8,807 Netflix records in Snowflake, performed SQL analysis and created an interactive dashboard to explore Netflix content.
