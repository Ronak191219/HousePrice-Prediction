# 🏠 House Price Prediction using Machine Learning

A Machine Learning web application that predicts house prices based on property features such as area, bedrooms, bathrooms, parking, furnishing status, and other amenities.

## 🔗 Quick Links

- 🚀 **Live Demo:** https://house-price-prediction-ronak.streamlit.app/

💡 Try the live application to explore real-time employee attrition predictions through an interactive Streamlit interface.

---

## 📌 Project Overview

This project aims to predict house prices using Machine Learning by analyzing various property features. It covers the complete ML pipeline including data preprocessing, exploratory data analysis (EDA), model training, evaluation, and deployment using Streamlit.

The application allows users to enter house details through an interactive web interface and instantly receive the estimated house price.

---

## 📊 Dataset Information

- **Dataset Size:** 545 Houses
- **Features:** 13
- **Target Variable:** House Price

### Features Used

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

---

## ⚙️ Project Workflow

### 1️⃣ Data Understanding

- Loaded dataset using Pandas
- Explored data structure
- Checked data types
- Verified missing values
- Checked duplicate records

### 2️⃣ Data Preprocessing

- Applied One-Hot Encoding on categorical features
- Prepared data for machine learning models
- Split dataset into Training and Testing sets (80:20)

### 3️⃣ Exploratory Data Analysis (EDA)

Created visualizations including:

- 📈 House Price Distribution
- 🔥 Correlation Heatmap
- 📊 Feature Correlation with Price
- 🎯 Actual vs Predicted Price
- 🏡 Area vs House Price

These visualizations helped identify the most influential features affecting house prices.

---

## 🤖 Machine Learning Models

The following regression models were trained and compared:

- Linear Regression
- Random Forest Regressor

---

## 📊 Model Performance

| Model | MAE | RMSE | R² Score |
|------|------:|------:|------:|
| Linear Regression | 736,886 | 910,873 | **0.756** |
| Random Forest | 709,986 | 939,765 | 0.740 |

### ✅ Selected Model

**Linear Regression**

Reason:

- Higher R² Score
- Lower RMSE
- Better overall performance on this dataset

---

## 🔍 Key Insights

- Larger houses generally have higher prices.
- Area is the most influential feature for prediction.
- Bathrooms and Air Conditioning positively impact house prices.
- Linear Regression performs better because the dataset is relatively small and exhibits a mostly linear relationship.

---

## 💻 Streamlit Web Application

The project includes a user-friendly Streamlit application where users can:

- Enter house details
- Predict house prices instantly
- Get results through an interactive interface

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Jupyter Notebook

---

## 📂 Project Structure

```
HousePrice-Prediction/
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

---

## 🚀 Installation

### Clone Repository

```bash
git clone https://github.com/Ronak191219/HousePrice-Prediction.git
```

### Navigate to Project Folder

```bash
cd HousePrice-Prediction
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

Open the local Streamlit URL shown in the terminal to start predicting house prices.

---

## 📸 Project Outputs

The project includes:

- Complete Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis
- Model Comparison
- Performance Evaluation
- Interactive Streamlit Application

---

## 🔮 Future Improvements

- Train using larger datasets
- Implement XGBoost and CatBoost
- Improve prediction accuracy
- Enhance Streamlit UI/UX
- Include location-based features
- Add map integration

---

## 🎯 Conclusion

This project provided hands-on experience with the complete Machine Learning workflow—from data preprocessing and visualization to model training, evaluation, and deployment. It demonstrates how proper feature analysis and model evaluation help in building an effective predictive application.

---

## 👨‍💻 Author

**Ronak**

GitHub: https://github.com/Ronak191219