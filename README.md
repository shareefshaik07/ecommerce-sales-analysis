# Retail Sales Data Analysis 📊

## 📌 Project Overview

This project focuses on Exploratory Data Analysis (EDA) of an Online Retail dataset using Python.

The main objective is to analyze retail transaction data, understand customer purchasing behaviour, identify sales trends, and explore revenue patterns across different countries and time periods.

Data cleaning, preprocessing, statistical analysis, and visualization techniques are used to extract meaningful insights from the dataset.

## 🎯 Objectives

- Understand the structure and characteristics of the retail dataset.
- Identify and handle missing values.
- Clean and preprocess transaction data.
- Analyze customer purchasing behaviour.
- Identify the top customers based on order frequency and spending.
- Explore monthly and daily order trends.
- Analyze product pricing and free products.
- Examine country-wise orders and revenue.
- Visualize sales patterns using charts and graphs.

## 🛠️ Technologies & Libraries Used

- **Python** – Programming language
- **NumPy** – Numerical operations
- **Pandas** – Data manipulation and analysis
- **Matplotlib** – Data visualization
- **Seaborn** – Statistical data visualization

## 📂 Project Structure

```text
project1/
│
├── config/
│   └── settings.py
│
├── data/
│   ├── raw/
│   │   └── data.csv
│   └── processed/
│   │   └── cleaned.csv
│
├── src/
│   ├── main.py
│
├── requirements.txt
│
└── README.md
```

*Note: The dataset filename and folder structure should match your actual project setup.*

## 📊 Analysis Performed

### 1. Data Exploration
- Checked dataset dimensions.
- Examined column names and data types.
- Displayed the first and last five records.
- Generated descriptive statistics.

### 2. Data Cleaning and Preprocessing
- Renamed column names for better readability.
- Converted invoice dates into datetime format.
- Converted product descriptions to lowercase.
- Identified and removed missing values.
- Converted customer IDs into integer format.
- Removed transactions with non-positive quantities.
- Created a new `amount_spent` column.

### 3. Customer Analysis
- Analyzed the number of orders placed by each customer.
- Identified the top customers based on order frequency.
- Calculated total spending by each customer.
- Identified the top 10 highest-spending customers.

### 4. Time-Based Analysis
- Extracted year and month from invoice dates.
- Analyzed monthly order patterns.
- Examined the number of orders across different weekdays.

### 5. Product Price Analysis
- Examined unit price distributions.
- Used boxplots to identify price patterns.
- Identified free products and analyzed their frequency.

### 6. Country-Wise Analysis
- Analyzed the number of orders from different countries.
- Compared country-wise sales revenue.
- Visualized country-wise performance with and without the United Kingdom.

## 📈 Visualizations

The project includes the following visualizations:

- Number of orders by customer.
- Money spent by different customers.
- Monthly order trends.
- Daily order trends.
- Unit price distribution using boxplots.
- Monthly frequency of free products.
- Country-wise order distribution.
- Country-wise revenue distribution.

## ⚙️ Installation and Usage

### Step 1: Clone the repository

```bash
git clone https://github.com/your-username/retail-sales-data-analysis.git
```

### Step 2: Navigate to the project directory

```bash
cd retail-sales-data-analysis
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure the dataset path

Update `RAW_FILE_PATH` in `config/settings.py` to point to your dataset.

### Step 5: Run the project

```bash
python main.py
```

## 📚 Key Learning Outcomes

- Practical experience with Python for data analysis.
- Understanding data cleaning and preprocessing.
- Working with Pandas DataFrames.
- Applying grouping and aggregation techniques.
- Extracting date and time information.
- Performing customer and sales analysis.
- Creating meaningful data visualizations.

## 🚀 Future Improvements

- Perform advanced customer segmentation using RFM analysis.
- Build an interactive sales dashboard using Power BI or Streamlit.
- Perform product-level sales analysis.
- Apply statistical analysis to identify deeper business insights.
- Develop sales forecasting models using machine learning.

## 👨‍💻 Author

**Your Name**

GitHub: [Your GitHub Profile](https://github.com/your-username)

---

⭐ If you find this project useful, consider giving it a star!
