# Data-Exploration-and-Visualization – 18-Problem-Statements
This repository contains solutions to 18 data exploration, data cleaning, visualization, and machine learning tasks. Each problem focuses on a different aspect of working with real-world datasets, ranging from text processing and NumPy operations to EDA, regression, and classification models.
A Google Drive link to all datasets can be placed here:

Datasets Link: https://drive.google.com/drive/folders/1-Zk4GyiJfZnIeDIE7Pp2Pv1y3BedBTqg?usp=sharing

Problem Statements Overview
1. Word Frequency in Social Media Text

Reads a social media text file, identifies the 10 most frequent words, visualizes them using a bar graph, and provides a brief summary.

2. Word Frequency in DeepSeek Technical Text

Reads a technical text file, removes stopwords, extracts the 10 most common meaningful words, and visualizes them in a bar chart.

3. Simple Employee Management System

Creates a basic employee dataset and presents:

Average salary by department

Top 10 highest salaried employees

Percentage of employees with average rating ≥ 60

4. NGO Volunteer Management System

Manages volunteer information and analyzes:

Average hours spent per program

Top 10 volunteers by yearly hours

Volunteer retention across years

5. Basic Matrix Operations (NumPy)

Demonstrates NumPy operations including addition, subtraction, multiplication, division, power, zeros, ones, shape, reshape, and arange.

6. More Matrix Practice (NumPy)

Creates and reshapes arrays, and performs element-wise and matrix (dot) operations.

7. Cleaning Weather Data (Rainfall Outliers)

Reads weather data, summarizes statistics, identifies rainfall outliers using IQR, fixes them, reports affected rows, and saves cleaned data.

8. Cleaning NBA Player Stats

Cleans NBA player statistics by treating outliers, then lists top 10 players by PER after cleaning.

9. EDA and Visualization for Income Data

Performs EDA on adult income data with histograms, box plots, bar charts, and saves results into eda_summary.csv.

10. EDA and Visualization for Recipe Data

Analyzes recipe dataset and creates histogram of ABV, box plot of IBU by style, and a bar chart of top 10 beer styles.

11. NBA Data Visualizations

Generates:

Scatter plot (Points vs Assists)

Histogram (3P%)

Correlation heatmap

12. Weather Data Visualizations

Creates:

Line chart of MaxTemp vs Date for one city

Histogram of rainfall

Feature correlation heatmap

13. Sales Data Correlation Study

Analyzes BigMart sales data via histograms, scatter plots, Spearman heatmap, and lists top 10 correlated feature pairs.

14. Recipe Data Feature Study

Creates pairplots, correlation heatmaps, identifies redundant features, and retains the most useful ones.

15. Regression Model for NBA Player Points

Builds a regression model predicting PTS using multiple features. Evaluates with RMSE, MAE, R², and visualizes residuals and predictions.

16. Regression Model for Maximum Temperature

Predicts MaxTemp using weather features, evaluates performance, and visualizes predicted vs actual values.

17. Income Classification Model

Builds a classification model to predict income group (<=50K or >50K). Reports Accuracy, Precision, Recall, F1, ROC-AUC, and comparison plots.


To run all scripts in this repository, install the following:
numpy
pandas
matplotlib
seaborn
scikit-learn
scipy
statsmodels
18. Rain Prediction Classification Model

Predicts whether it will rain tomorrow using weather data. Evaluates using confusion matrix, ROC curve, PR curve, and identifies best probability threshold.
