# 🍽️ Restaurant Growth Potential Modeling & Strategic Classification System

## 📌 Project Overview

This project introduces a strategic, data-driven framework to evaluate restaurant growth readiness and classify restaurants into actionable business archetypes.

The system analyzes operational, financial, channel, and logistics data to identify:

- High-growth restaurants
- Aggregator-dependent businesses
- Scalable self-delivery leaders
- Stable local performers
- Overextended low-return restaurants

The project combines Machine Learning, Clustering, and Business Intelligence techniques to support data-driven expansion decisions.

---

## 🎯 Problem Statement

Restaurant expansion decisions are often based on intuition rather than data.

This project answers:

> Which restaurants are structurally positioned for sustainable growth, and how should they be classified?

---

## 📊 Dataset

**Dataset:** SkyCity Auckland Restaurants & Bars

Features include:

- Restaurant Information
- Revenue & Profit
- Delivery Channels
- Cost Structure
- Logistics Information
- Growth Indicators

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook
- Joblib

---

## 📈 Data Science Workflow

### 1. Data Cleaning
- Missing Value Handling
- Feature Transformation
- Data Validation

### 2. Feature Engineering
Created:

- TotalRevenue
- TotalProfit
- ProfitMargin
- AggregatorDependence
- ExpansionHeadroom

### 3. Data Preprocessing
- StandardScaler
- OneHotEncoder
- ColumnTransformer

### 4. Dimensionality Reduction
- Principal Component Analysis (PCA)

### 5. Unsupervised Learning
- K-Means Clustering

### 6. Growth Potential Index (GPI)
Custom scoring framework based on:

- Growth Momentum
- Profitability
- Average Order Value
- Expansion Potential

### 7. Recommendation Engine

Recommendations include:

- Expand
- Rebalance Channels
- Optimize Costs
- Hold / Stabilize

---

## 📊 Dashboard Features

✅ Executive Dashboard

✅ KPI Cards

✅ Cluster Analysis

✅ Revenue vs Profit Visualization

✅ Restaurant Explorer

✅ Growth Potential Analysis

✅ Strategic Recommendation System

✅ Download Insights

---

## 📁 Project Structure
Restaurant_Growth_Project/

│
├── app.py
├── restaurant_growth.ipynb
├── restaurant_growth_final.csv
├── restaurant_growth_engineered.csv
├── preprocessor.pkl
├── pca.pkl
├── kmeans.pkl
├── gpi_scaler.pkl
├── requirements.txt

## 🚀 Run Locally

### Clone Repository

```bash
git clone https://github.com/Pritamdas16/Restaurant-Growth-Potential-Modeling-System.git
