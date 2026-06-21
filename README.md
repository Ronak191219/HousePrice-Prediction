# 🏠 House Price Prediction 

## About the Project

This project focuses on predicting house prices using Machine Learning based on different features of a house. The main objective was to understand how different property characteristics influence the final selling price and build a model that can estimate the price of a house with reasonable accuracy.

The project covers the complete machine learning workflow, starting from data exploration and preprocessing to model training, evaluation, visualization, and finally a simple Streamlit web application where users can enter house details and get a predicted price.

# Dataset Information

The dataset contains information about **545 houses** with **13 attributes** describing different features of a property.

### Features

- Area
- Bedrooms
- Bathrooms
- Stories
- Parking
- Main Road Access
- Guest Room
- Basement
- Hot Water Heating
- Air Conditioning
- Preferred Area
- Furnishing Status

### Target Variable

**Price** – Selling price of the house.

# Project Workflow

### 1. Data Understanding

- Loaded the dataset using Pandas
- Explored rows, columns, and data types
- Identified the target variable
- Checked missing values
- Checked duplicate records

### 2. Data Preprocessing

- Converted categorical columns into numerical values using **One-Hot Encoding**
- Prepared the dataset for machine learning models

### 3. Data Visualization

Different visualizations were created to understand the dataset better.

- Distribution of House Prices
- Correlation Heatmap
- Feature Correlation with House Price
- Actual vs Predicted Price
- Area vs House Price

These charts helped in identifying important relationships between different features and the target variable.

### 4. Model Building

Two regression models were trained.

- Linear Regression
- Random Forest Regressor

The dataset was divided into:

- **80% Training Data**
- **20% Testing Data**

### 5. Model Evaluation

The models were compared using:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

After comparing both models, **Linear Regression** performed slightly better on this dataset and was selected as the final prediction model.

# Results

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| Linear Regression | 736886 | 910873 | 0.756 |
| Random Forest | 709986 | 939765 | 0.740 |

Although Random Forest achieved a slightly lower MAE, Linear Regression provided a better overall balance with a higher R² score and lower RMSE.

---

# Key Observations

Some interesting observations from the project were:

- House area has the strongest impact on house price.
- Houses with larger areas generally have higher selling prices.
- Bathrooms and air conditioning also contribute positively to price.
- Linear Regression performed slightly better than Random Forest for this dataset because the dataset is relatively small and the relationship between features and price is mostly linear.

# Streamlit Application

A simple Streamlit application was developed to make the project interactive.

The application allows users to:

- Enter house details
- Predict house price instantly
- View prediction in a user-friendly interface

Run the application using:

```bash
streamlit run app.py
```

# Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

# Project Structure

```
HousePricePrediction_Ronak/
│
├── analysis.ipynb
├── app.py
├── model.pkl
├── Housing.csv
├── requirements.txt
├── README.md
├── summary.docx
├── summary.pdf
│
├── charts/
│   ├── chart1_price_distribution.png
│   ├── chart2_correlation_heatmap.png
│   ├── chart3_price_correlation.png
│   ├── chart4_actual_vs_predicted.png
│   └── chart5_area_vs_price.png
│
└── .gitignore
```

# How to Run

### Clone the repository

```bash
git clone https://github.com/Ronak191219/HousePrice-Prediction.git
```

### Open the project folder

```bash
cd HousePrice-Prediction
```

### Install required libraries

```bash
pip install -r requirements.txt
```

### Run the Streamlit application

```bash
streamlit run app.py
```

After running the above command, open the local Streamlit URL shown in the terminal and enter the house details to predict the estimated price.

# Project Output

The project successfully predicts house prices using the trained Linear Regression model.

Apart from prediction, the notebook also includes data preprocessing, model comparison, evaluation metrics, and several visualizations that explain the relationship between different housing features and house prices.

# Future Improvements

Some possible improvements for this project include:

- Training with a larger dataset
- Trying advanced regression models like XGBoost or CatBoost
- Deploying the application online
- Improving the Streamlit user interface
- Adding more house-related features such as location and nearby facilities

# Conclusion

Working on this project helped me understand the complete machine learning pipeline in a practical way. From cleaning the data to comparing different models and building a small web application, every step provided hands-on experience. It also showed how data visualization and proper evaluation help in selecting the right model instead of simply choosing the most complex one.