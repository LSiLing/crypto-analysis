# Cryptocurrency Market Analysis

A Python data analysis project exploring price trends, volatility, and correlation between Bitcoin (BTC), Ethereum (ETH), and Ripple (XRP) over the last 12 months.

This is one of my first Python projects, built while learning data analysis fundamentals.

---

## What this project does

- Fetches historical price data from Yahoo Finance using `yfinance`
- Calculates and visualizes **percentage returns** over 12 months
- Analyzes **volatility** (coefficient of variation) for each cryptocurrency
- Builds a **correlation matrix** to show how the three assets move together
- Exports a clean report to Excel with separate sheets per cryptocurrency

---

## Key findings

- **ETH** showed the highest volatility (~30%), making it the riskiest asset in this period
- **BTC and XRP** are strongly correlated (0.91), meaning they tend to move together
- All three cryptocurrencies are positively correlated — typical behavior in the crypto market

---

## Charts

![Returns](returns.png)
![Volatility](volatility.png)
![Correlation](correlation.png)

---

## Technologies used

- Python 3.13
- pandas
- matplotlib
- seaborn
- yfinance
- openpyxl

---

## How to run

1. Clone the repository
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Run the analysis:
```
python main.py
```

---

## Output files

- `returns.png` — line chart of percentage returns
- `volatility.png` — bar chart of volatility per cryptocurrency
- `correlation.png` — heatmap of correlation matrix
- `crypto_report.xlsx` — Excel report with separate sheets per cryptocurrency

---

## What I learned

During this project I gained a better understanding of working with data and creating charts in Python. The most challenging part was figuring out what information to put on each chart to make it readable — for example, dealing with the scale difference between BTC (80k+) and XRP (under $3) on the same plot. Organizing and refactoring the code to make it cleaner and shorter was also a challenge I didn't expect.

The analysis itself confirmed what I already knew about crypto markets, but it was interesting to visualize it myself for the first time. The math behind volatility and returns was new territory for me — I'm just starting to learn statistics, so this was a good first step.

---

## Author

LSiLing | [GitHub](https://github.com/LSiLing)
