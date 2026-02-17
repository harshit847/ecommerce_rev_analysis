# 📊 E-Commerce Revenue & Growth Analysis

## 🔹 Project Overview

This project is an end-to-end data analysis system designed to analyze e-commerce business performance using SQL and Python.  
It focuses on understanding revenue trends, profitability, customer behavior, and growth patterns.

The project simulates a real-world analytics workflow by combining database management, data querying, and visualization.

---

## 🔹 Business Objective

The main goals of this project are:

- Analyze total and monthly revenue
- Measure business profitability
- Identify high-performing months
- Track month-over-month growth
- Visualize business trends
- Support data-driven decision making

---

## 🔹 Tools & Technologies

- Programming Language: Python
- Database: SQLite
- Data Analysis: SQL, Pandas
- Visualization: Matplotlib
- Environment: VS Code

---

## 🔹 Dataset Description

The project uses three relational tables:

### 1. Customers Table
Stores customer information.

| Column Name   | Description           |
|---------------|-----------------------|
| customer_id   | Unique customer ID    |
| name          | Customer name         |
| city          | Customer location     |
| signup_date   | Registration date     |

### 2. Products Table
Stores product details.

| Column Name   | Description           |
|---------------|-----------------------|
| product_id    | Unique product ID     |
| product_name  | Product name          |
| category      | Product category      |
| price         | Selling price         |
| cost          | Production cost       |

### 3. Orders Table
Stores transaction data.

| Column Name   | Description           |
|---------------|-----------------------|
| order_id      | Unique order ID       |
| customer_id   | Customer reference    |
| product_id    | Product reference     |
| quantity      | Units sold            |
| order_date    | Order date            |

---

## 🔹 Database Design

The database follows a relational structure where:

- Customers and Products are linked to Orders using foreign keys
- This structure enables efficient JOIN operations
- Ensures data consistency and integrity

---

## 🔹 Data Analysis Process

### Step 1: Database Creation
- Created SQLite database
- Defined relational tables
- Inserted sample transactional data

### Step 2: Revenue Calculation
Revenue is calculated using:

```
Revenue = Quantity × Product Price
```

This helps measure overall business performance.

### Step 3: Profit Calculation
Profit is calculated using:

```
Profit = Quantity × (Price - Cost)
```

This reflects actual business margins.

### Step 4: Monthly Performance Analysis
Grouped sales data by month to calculate:

- Monthly Revenue
- Monthly Profit
- Month-over-Month Growth

Growth is calculated using pandas `pct_change()` function.

### Step 5: Trend Smoothing
Applied 3-month rolling average to reduce short-term fluctuations and identify long-term trends.

### Step 6: Data Visualization
Created an interactive line chart displaying:

- Revenue trend
- Profit trend
- Rolling average
- Best performing month

---

## 🔹 Key Insights

Some of the insights generated from the analysis:

- Electronics category contributed the highest revenue
- March recorded the highest sales and profit
- Revenue showed consistent growth after February
- Rolling average indicates long-term positive trend

---

## 🔹 Project Structure

```
Project_1/
│
├── ecommerce_analysis.py
├── ecommerce.db
├── README.md
└── output_charts/
```

---

## 🔹 How to Run This Project

1. Clone or download the project
2. Open the folder in VS Code
3. Install required libraries

```
pip install pandas matplotlib
```

4. Run the Python file

```
python ecommerce_analysis.py
```

5. View the generated charts

---

## 🔹 Interview Preparation (FAQs)

### Q1. Why did you use SQLite?
SQLite is lightweight, easy to manage, and suitable for small to medium analytical projects without requiring a server setup.

### Q2. How is revenue calculated?
Revenue is calculated by multiplying quantity with product price using SQL joins.

### Q3. Why use rolling average?
Rolling average helps smooth short-term fluctuations and identify long-term trends.

### Q4. What business value does this project provide?
This project helps management understand performance trends, identify profitable products, and make data-driven decisions.

### Q5. What improvements can be made?
- Add real-world datasets
- Integrate Power BI/Tableau
- Automate ETL pipeline
- Include predictive analysis

---

## 🔹 Author

Harshit Rai  
Aspiring Data Analyst

---

## 🔹 License

This project is created for learning and portfolio purposes.
