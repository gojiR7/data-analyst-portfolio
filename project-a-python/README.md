# Brazilian E-Commerce Sales Analysis Using Python

## 1. Project Overview

This project focuses on analyzing Brazilian e-commerce transaction data from Olist using Python. The analysis aims to identify sales trends, product category performance, customer distribution, order value patterns, and the relationship between product prices and shipping costs.

The project applies data understanding, data quality assessment, data cleaning, data integration, exploratory data analysis (EDA), and business insight development.

## 2. Business Problem

E-commerce businesses need to understand their sales performance and customer purchasing patterns to support better business decisions.

This project addresses the following questions:

- How do sales values change over time?
- Which product categories generate the highest sales?
- What is the distribution of customer order values?
- Which Brazilian states contribute the most to sales?
- Is there a relationship between product prices and shipping costs?

## 3. Dataset Information

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Source:** Kaggle

**Publisher:** Olist

**License:** CC BY-NC-SA 4.0

Dataset link: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

Five CSV files were used:

| Dataset | Initial Rows |
|---|---:|
| Orders | 99,441 |
| Order Items | 112,650 |
| Products | 32,951 |
| Customers | 99,441 |
| Product Category Translation | 71 |

The dataset contains information about orders, products, customers, transaction values, and product categories.

## 4. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code

## 5. Data Understanding

The initial data exploration examined:

- Dataset dimensions and column structures.
- Data types.
- Missing values.
- Duplicate records.
- Sample observations.

The initial assessment identified missing values primarily in the Orders and Products datasets.

The Orders dataset contained missing timestamps, while the Products dataset contained 610 records with missing product category and related descriptive information.

No complete duplicate rows were identified in the five datasets during the initial assessment.

## 6. Data Cleaning and Preparation

The following steps were performed:

1. Loaded the five original CSV datasets using Pandas.
2. Converted order timestamp columns into datetime data types.
3. Filtered orders with the `delivered` status for completed-sales analysis.
4. Combined Orders, Order Items, Products, Customers, and Product Category Translation using appropriate JOIN operations.
5. Replaced missing English product category labels with `Unknown`.
6. Created additional analytical columns, including:
   - `order_month`
   - `total_item_value`
   - `total_order_value`
7. Saved the resulting analytical dataset as `olist_sales_clean.csv`.

The final dataset contains:

| Metric | Result |
|---|---:|
| Delivered Orders | 96,478 |
| Transaction Item Rows | 110,197 |
| Total Columns | 30 |
| Product Categories, Including Unknown | 72 |

Missing timestamps and unavailable product attributes were retained rather than filled with unsupported assumptions.

## 7. Data Validation

The merged dataset was validated against the original transaction data.

Validation results:

- Expected delivered item rows: 110,197.
- Actual merged rows: 110,197.
- Original delivered item sales value: R$13,221,498.11.
- Merged dataset item sales value: R$13,221,498.11.
- Duplicate combinations of `order_id` and `order_item_id`: 0.

The validation confirmed that the JOIN process preserved the expected transaction rows and item sales values.

## 8. Exploratory Data Analysis

Five visualizations were created:

### 8.1 Monthly Sales Trend

Examines monthly sales performance based on product item values.

![Monthly Sales Trend](visualizations/01_monthly_sales.png)

### 8.2 Top 10 Product Categories by Sales

Identifies the product categories with the highest total item sales values.

![Top Product Categories](visualizations/02_top_categories.png)

### 8.3 Distribution of Order Values

Examines the distribution of order values, including product prices and shipping costs.

![Order Value Distribution](visualizations/03_order_distribution.png)

### 8.4 Top 10 States by Sales Value

Identifies the Brazilian states contributing the highest item sales values.

![Top States](visualizations/04_top_states.png)

### 8.5 Product Price vs Freight Value

Examines the relationship between product prices and shipping costs.

![Price vs Freight](visualizations/05_price_vs_freight.png)

## 9. Key Business Insights

### Insight 1: Monthly Sales Performance

November 2017 recorded the highest monthly item sales value at R$987,765.37, followed by May 2018 at R$977,544.69.

This indicates substantial sales activity during these periods, although monthly performance fluctuated.

### Insight 2: Leading Product Categories

Health Beauty generated the highest item sales value at R$1,233,131.72, followed by Watches Gifts at R$1,166,176.98 and Bed Bath Table at R$1,023,434.76.

Health Beauty contributed approximately 9.33% of total item sales value.

### Insight 3: Order Value Distribution

The average order value was R$159.83, while the median was R$105.28.

The difference indicates a right-skewed distribution, suggesting that a relatively small number of high-value orders increase the overall average.

### Insight 4: Geographic Sales Distribution

São Paulo (SP) generated the highest item sales value at R$5,067,633.16, representing approximately 38.33% of total item sales value.

This indicates a concentration of sales activity in São Paulo compared with other Brazilian states.

### Insight 5: Product Price and Shipping Costs

The Pearson correlation coefficient between product prices and shipping costs was 0.4127.

This indicates a moderate positive linear relationship between the two variables. However, correlation does not establish causation.

## 10. Business Recommendations

Based on the analysis, the following recommendations are proposed:

- Maintain product availability in high-performing categories, particularly Health Beauty and Watches Gifts.
- Evaluate promotional activities during periods with higher sales values.
- Consider product bundling and complementary product recommendations to encourage higher order values.
- Maintain distribution performance in São Paulo while evaluating growth opportunities in other states.
- Review shipping cost policies and evaluate opportunities for targeted shipping promotions.

## 11. Project Limitations

- The analysis focuses on orders with a delivered status.
- Sales values represent product prices and do not represent net profit.
- The dataset does not provide all operational, marketing, and business cost components required for profitability analysis.
- Missing product information was not arbitrarily imputed.
- The Pearson correlation result describes association, not causation.
- The analysis uses historical transaction data and does not establish future sales performance.

## 12. Project Structure

```text
project-a-python/
├── 01_data_understanding.py
├── 02_data_quality_check.py
├── 03_data_cleaning.py
├── 04_data_validation.py
├── 05_eda_analysis.py
├── 06_business_insights.py
├── visualizations/
│   ├── 01_monthly_sales.png
│   ├── 02_top_categories.png
│   ├── 03_order_distribution.png
│   ├── 04_top_states.png
│   └── 05_price_vs_freight.png
└── README.md
```

## 13. How to Run This Project

### Step 1: Clone or download the repository

### Step 2: Install the required libraries

```bash
pip install pandas numpy matplotlib seaborn
```

### Step 3: Download the dataset

Download the Brazilian E-Commerce Public Dataset by Olist from Kaggle.

Extract the five required CSV files into:

```text
data/raw/
```

The `data/raw/` and `data/processed/` folders are located in the parent project directory.

### Step 4: Run the analysis scripts

Execute the scripts from the main project directory:

```bash
python project-a-python/01_data_understanding.py
python project-a-python/02_data_quality_check.py
python project-a-python/03_data_cleaning.py
python project-a-python/04_data_validation.py
python project-a-python/05_eda_analysis.py
python project-a-python/06_business_insights.py
```

The cleaned dataset will be saved in `data/processed/`, while the five visualizations will be saved in `project-a-python/visualizations/`.

## 14. Data Source and License

This project uses the Brazilian E-Commerce Public Dataset by Olist, published on Kaggle.

Dataset source: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

License: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0).

The original dataset is not included in this project repository. Users should obtain the dataset from its original source and comply with the applicable license terms.

---

**Project:** Brazilian E-Commerce Sales Analysis Using Python

**Category:** Data Cleaning, Exploratory Data Analysis, and Business Analytics

**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn