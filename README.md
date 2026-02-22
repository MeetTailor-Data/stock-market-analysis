# Stock Market Data Analysis Using Pandas & NumPy (Python)

## Project Description

The Stock Market Data Analysis project is a Python application that uses Pandas and NumPy to analyze stock price data over multiple trading days. The program performs structured DataFrame operations to calculate daily price changes, percentage returns, identify bullish days, detect high-volume trading days, determine highest closing price, and compute basic statistical insights.

This project demonstrates practical financial data analysis using Pandas and NumPy and is suitable for beginners learning stock market analytics and time-series data processing in Python.

The application executes once and displays all computed results in the terminal.

---

## Features

* Store stock price data using a Pandas DataFrame
* Calculate daily price change (Close − Open)
* Calculate percentage change
* Identify days when stock price increased
* Detect highest closing price and its date
* Filter high-volume trading days
* Sort data by percentage change
* Generate basic statistical insights
* Classify market trend as Bullish or Bearish

---

## Concepts Used

### Python Fundamentals

* Variables
* Dictionaries and lists
* Arithmetic operations
* Output display formatting

### Pandas Concepts

* DataFrame creation
* Date range generation
* Column creation using arithmetic operations
* Conditional filtering
* Sorting using sort_values()
* Aggregation using mean(), max(), min()
* Index-based row selection using idxmax()

### NumPy Concepts

* Conditional column creation using where()

### Programming Concepts

* Financial data analysis
* Time-series processing
* Percentage return calculation
* Volume-based filtering
* Trend classification
* Statistical evaluation

---

## Project Structure

```
stock-market-analysis/
│
├── stock_analysis.py
└── README.md
```

---

## How to Run the Program

### Requirements

* Python 3.x installed on the system
* Pandas library installed
* NumPy library installed

### Steps

1. Open terminal or command prompt
2. Navigate to the project directory
3. Run the following command:

```
python stock_analysis.py
```

---

## Operations Performed

```
1. Create stock price DataFrame
2. Calculate daily price change
3. Calculate percentage change
4. Identify days when stock increased
5. Find highest closing price and corresponding date
6. Filter high-volume trading days (Volume > 1800)
7. Sort data by percentage change (descending)
8. Calculate basic statistics (average close, max volume, min low)
9. Add Trend column (Bullish/Bearish)
```

---

## Sample Output

```
Highest Closing Price: 115
Date of Highest Close: 2024-01-10
Average Close Price: 107.4
Maximum Volume: 2500
Minimum Low Price: 99
```

---

## Edge Cases Handled

* Accurate percentage change calculation
* Proper identification of highest closing date
* Correct filtering for high trading volume
* Reliable trend classification using conditional logic
* Safe sorting without data corruption

---

## Author

Meet Tailor
Python Programming Learner

---

## License

This project is created for learning and educational purposes only.

---

## Project Status

Completed

Last Updated: 2026
