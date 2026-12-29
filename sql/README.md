# Project B — SQL Business Analysis

## 1. Project Overview

This project analyzes the Brazilian E-Commerce Public Dataset by Olist using SQL and MySQL.

The main objective is to answer business-related questions about order trends, order status, product revenue, customer locations, and delivery performance.

The analysis uses SQL queries to extract, aggregate, and interpret data to identify business patterns and potential areas for improvement.

## 2. Dataset Description

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Database:** `olist_ecommerce`

The analysis uses the following tables:

| Table | Description |
|---|---|
| `orders` | Order information, timestamps, status, and delivery dates |
| `order_items` | Product items, prices, and freight values |
| `products` | Product information and category |
| `customers` | Customer location information |
| `category_translation` | Portuguese-to-English product category translation |

## 3. Business Questions and Analysis

### Q1. How many orders are placed each month?

**Purpose:** Analyze monthly order trends.

**Key findings:**
- Monthly order volume generally increased throughout 2017.
- November 2017 recorded the highest number of orders, with 7,544 orders.
- Order volume remained relatively high during January–August 2018.

**Business insight:**

The increase in monthly orders during 2017 indicates business growth in the observed period. November 2017 was the strongest month by order volume. The partial months at the beginning and end of the dataset should be considered when interpreting the trend.

### Q2. What is the distribution of order statuses?

**Purpose:** Understand the overall order status composition.

**Key findings:**
- Delivered orders: 96,478 (97.02%).
- Shipped orders: 1,107 (1.11%).
- Canceled orders: 625 (0.63%).
- Unavailable orders: 609 (0.61%).

**Business insight:**

Most recorded orders have a delivered status, representing 97.02% of all orders. However, canceled and unavailable orders remain relevant operational indicators that may require further investigation.

### Q3. How much revenue and freight are generated monthly?

**Purpose:** Analyze monthly product revenue and freight.

**Key findings:**
- November 2017 generated the highest product revenue at R$1,010,271.37.
- April and May 2018 each generated approximately R$996,000 in product revenue.
- March 2018 recorded the highest monthly freight total at R$171,913.38.

**Business insight:**

November 2017 was the strongest month in terms of product revenue, consistent with its high order volume. Freight costs also represent a substantial component of transaction value and should be monitored separately from product revenue.

**Note:** Product revenue represents the sum of item prices, not net profit. Freight is reported separately.

### Q4. What is the average order value each month?

**Purpose:** Analyze monthly average order value (AOV).

**Key findings:**
- October 2016 recorded the highest overall AOV at R$160.74.
- January 2017 recorded the highest AOV among the full months of 2017 at R$152.49.
- May 2018 recorded the highest AOV among the full months of 2018 at R$145.41.

**Business insight:**

Monthly order volume and average order value do not always move in the same direction. For example, November 2017 generated the highest monthly product revenue, but its AOV was R$135.59. This indicates that high revenue can be driven by transaction volume rather than a higher average spending per order.

**Note:** AOV is calculated using product prices and excludes freight charges.

### Q5. Which product categories generate the highest revenue?

**Purpose:** Identify the top 10 product categories by revenue.

**Top 10 categories:**

| Product Category | Total Orders | Revenue |
|---|---:|---:|
| Health & Beauty | 8,836 | R$1,258,681.34 |
| Watches & Gifts | 5,624 | R$1,205,005.68 |
| Bed Bath Table | 9,417 | R$1,036,988.68 |
| Sports & Leisure | 7,720 | R$988,048.97 |
| Computers & Accessories | 6,689 | R$911,954.32 |
| Furniture & Decor | 6,449 | R$729,762.49 |
| Cool Stuff | 3,632 | R$635,290.85 |
| Housewares | 5,884 | R$632,248.66 |
| Auto | 3,897 | R$592,720.11 |
| Garden Tools | 3,518 | R$485,256.46 |

**Business insight:**

Health & Beauty generated the highest product revenue, followed by Watches & Gifts. Meanwhile, Bed Bath Table recorded the highest number of orders among the top 10 categories. This demonstrates that categories with the highest order count do not necessarily generate the highest revenue.

### Q6. Which customer states generate the highest revenue?

**Purpose:** Identify the top 10 states by product revenue.

**Top 10 states:**

| Customer State | Total Orders | Revenue |
|---|---:|---:|
| SP | 41,375 | R$5,202,955.05 |
| RJ | 12,762 | R$1,824,092.67 |
| MG | 11,544 | R$1,585,308.03 |
| RS | 5,432 | R$750,304.02 |
| PR | 4,998 | R$683,083.76 |
| SC | 3,612 | R$520,553.34 |
| BA | 3,358 | R$511,349.99 |
| DF | 2,125 | R$302,603.94 |
| GO | 2,007 | R$294,591.95 |
| ES | 2,025 | R$275,037.31 |

**Business insight:**

São Paulo (SP) dominates the revenue contribution, generating approximately R$5.20 million. Its revenue is substantially higher than the second-ranked state, Rio de Janeiro (RJ). The concentration of revenue in these locations may help businesses prioritize market and logistics strategies.

**Note:** Customer states represent customer locations, not seller locations.

### Q7. Which customer states have the longest delivery time?

**Purpose:** Analyze average delivery duration by state.

**Key findings:**
- Roraima (RR) recorded the longest average delivery time at 29.34 days, based on 41 delivered orders.
- Amapá (AP) followed with 27.18 days.
- São Paulo (SP) recorded the shortest average delivery time at 8.70 days, based on 40,494 delivered orders.
- The difference between the average delivery time in RR and SP was 20.64 days.

**Business insight:**

Delivery duration varies considerably across customer states. States with longer delivery times may require further evaluation of logistics coverage, shipping routes, and fulfillment operations.

**Note:** Delivery duration is calculated from purchase timestamp to customer delivery date using calendar-day differences. It includes order processing time and transportation time, not just courier transit time. Results for states with relatively few orders should be interpreted carefully.

### Q8. How many orders are delivered on time versus late?

**Purpose:** Evaluate delivery punctuality.

**Key findings:**

| Delivery Performance | Total Orders | Percentage |
|---|---:|---:|
| On-time | 88,644 | 91.89% |
| Late | 7,826 | 8.11% |
| Total | 96,470 | 100% |

**Business insight:**

Most delivered orders arrived on or before their estimated delivery dates, representing 91.89% of the analyzed orders. However, 8.11% arrived late. Delivery punctuality remains an important operational metric that can be monitored to identify opportunities for logistics improvement.

## 4. SQL Techniques Used

The project applies several SQL techniques:

- `SELECT` and `WHERE` for data retrieval and filtering.
- `COUNT()`, `SUM()`, and `AVG()` for aggregation.
- `GROUP BY` and `ORDER BY` for summarizing and ranking results.
- `INNER JOIN` and `LEFT JOIN` for combining related tables.
- Subquery for calculating order status percentages.
- `COALESCE()` for handling missing English category translations.
- `DATE_FORMAT()` and `DATEDIFF()` for date-based analysis.
- `ROUND()` for presenting numerical results.

## 5. Data and Analysis Limitations

Several limitations should be considered when interpreting the findings:

1. Product revenue is based on item prices and does not represent profit.
2. Average order value excludes freight charges.
3. Some months at the beginning and end of the dataset contain partial-period observations.
4. Delivery duration measures the period from purchase to customer receipt, including processing time.
5. State-level delivery averages may be less stable for states with fewer orders.
6. The delivery punctuality analysis uses delivered orders with an available customer delivery date.
7. The product category analysis uses the original Portuguese category name when an English translation is unavailable.

## 6. Conclusion

The SQL analysis provides an overview of Olist's order activity, product revenue, customer geography, and delivery performance.

The findings highlight several business patterns:

- Order volume and product revenue increased substantially during the observed growth period.
- Health & Beauty and Watches & Gifts were the highest-revenue product categories.
- São Paulo contributed the largest share of product revenue among customer states.
- Delivery duration varied across states.
- Most delivered orders arrived on time, although late deliveries remained an area for operational improvement.

These findings can support further business evaluation, particularly in sales performance, category management, regional market analysis, and logistics monitoring.

---

**Tools:** MySQL 8.0, MySQL Workbench, Visual Studio Code

**Project:** Data Analyst Portfolio — Project B: SQL Analysis