# House Price Prediction

# About This Project

During this project, I worked on predicting house prices using Machine Learning. The idea was to understand how different house features such as area, number of bedrooms, bathrooms, parking space, furnishing status, and other facilities affect the final price of a house.

The project starts with understanding and cleaning the dataset, followed by data preprocessing, visualization, model training, and performance evaluation.

# Dataset Information

The dataset contains information about 545 houses with 13 different attributes.

Some important features available in the dataset are:

* Area
* Bedrooms
* Bathrooms
* Stories
* Parking
* Main Road Access
* Guest Room
* Basement
* Air Conditioning
* Preferred Area
* Furnishing Status

The target variable of this project is **Price**, which represents the selling price of the house.

# What I Did

Data Understanding :
First, I loaded the dataset and explored its structure. I checked the number of rows and columns, identified the target variable, and verified whether any missing values were present.

Data Preprocessing :
After analyzing the dataset, I checked for duplicate records and converted all categorical features into numerical values using One-Hot Encoding so that they could be used for machine learning models.

Model Building :
I trained two different machine learning models:

* Linear Regression
* Random Forest Regressor

The dataset was divided into training and testing sets using an 80:20 split.

Model Evaluation :
To compare both models, I used:
* MAE (Mean Absolute Error)
* RMSE (Root Mean Squared Error)
* R² Score

After evaluation, Linear Regression performed slightly better overall and was selected as the final model.

Visualizations :
Several charts were created to better understand the dataset:

* House Price Distribution
* Correlation Heatmap
* Feature Correlation with Price
* Actual vs Predicted Price
* Area vs Price Relationship

These visualizations helped in understanding which features have the strongest impact on house prices.

Key Observations :
While working on the project, I noticed that house area has the strongest influence on price. Houses with larger areas generally have higher prices.

Bathrooms, air conditioning, and the number of stories also showed a positive relationship with house prices.

Another interesting observation was that Linear Regression performed slightly better than Random Forest on this dataset, even though Random Forest is usually considered a more powerful model. This happened because the dataset is relatively small and the relationships between features and price are mostly linear.

# Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Jupyter Notebook

# Project Structure

HousePricePrediction_Ronak/

├── analysis.ipynb

├── Housing.csv

├── summary.docx

├── summary.pdf

└── charts/

   ├── chart1_price_distribution.png

   ├── chart2_correlation_heatmap.png

   ├── chart3_price_correlation.png

   ├── chart4_actual_vs_predicted.png

   └── chart5_area_vs_price.png

# Conclusion

This project helped me understand the complete machine learning workflow, starting from data analysis and preprocessing to model training and evaluation. Through this project, I gained practical experience in handling real-world data, creating visualizations, comparing models, and making predictions using machine learning techniques.