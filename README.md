# Inventory Management – Stock Risk Prediction

A team-based Machine Learning project that predicts whether inventory items are at risk of **Stockout or Overstock** using historical inventory data.

**Live Application:** [Inventory Management – Stock Risk Prediction](https://inventory-management-dogskzx687l5tscvqqkiaf.streamlit.app/)

## Project Objective

The objective is to identify inventory risks and support better procurement, demand planning, and supply chain decisions.

- **Stockout:** Insufficient inventory to meet demand.
- **Overstock:** Excess inventory leading to increased holding and storage costs.

## Dataset

- **Records:** 5,000
- **Columns:** 11
- **Input Features:** 10
- **Target Variable:** `stock_status`

### Input Features

**Numerical Features**
- Current Stock
- Average Daily Demand
- Lead Time Days
- Reorder Point
- Sales Last 30 Days
- Stock Turnover Ratio
- Forecast Error

**Categorical Features**
- Season
- Item Category
- Supplier Reliability

**Target Classes:** `stockout` and `overstock`

## Project Workflow

1. Data Loading and Exploration
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Encoding and Scaling
5. Train-Test Split (80:20)
6. Model Training and Comparison
7. Model Evaluation
8. Best Model Selection
9. Streamlit Application Development

## Machine Learning Models

Three classification algorithms were evaluated:

- Logistic Regression
- Decision Tree
- Random Forest

### Model Evaluation

| Model | Accuracy | Stockout Precision | Stockout Recall | Stockout F1 |
|---|---:|---:|---:|---:|
| Logistic Regression | 97% | 76% | 100% | 86% |
| **Decision Tree** | **98%** | **92%** | **90%** | **91%** |
| Random Forest | 98% | 97% | 80% | 88% |

**Selected Model: Decision Tree**

The Decision Tree achieved the highest Macro F1 score of approximately **0.95** among the evaluated models.

## Streamlit Application

The project includes an interactive Streamlit application that allows users to:

- Enter inventory details.
- Select inventory and supplier attributes.
- Predict Stockout or Overstock conditions.
- View prediction results and input details.
- View prediction probabilities.

**Try the Live Application:**  
[Open Inventory Management App](https://inventory-management-dogskzx687l5tscvqqkiaf.streamlit.app/)

## Run Locally

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Technologies Used

Python, Pandas, Scikit-learn, Joblib, Streamlit, Jupyter Notebook, and Excel.

## Project Context

Completed as a collaborative team project as part of the **ExcelR Data Science Training Programme**.

The project demonstrates the application of machine learning classification techniques to inventory risk management.
