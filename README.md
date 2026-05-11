# Tech Stock Dashboard — DVIS4ILV 2026

Interactive dashboard built with **Python Dash + Plotly**.  
Covers 10 major tech companies (FAANG + Microsoft, Tesla, Uber, Walmart, Zoom) from 2015–2021.

## Local Setup

```bash
pip install -r requirements.txt
python app.py
# Open: http://127.0.0.1:8050
```

## Data

Place all CSV files in the `data/` folder:
```
data/
  Amazon.csv   Apple.csv    Facebook.csv  Google.csv  Microsoft.csv
  Netflix.csv  Tesla.csv    Uber.csv      Walmart.csv Zoom.csv
```
Columns required: `Date, Open, High, Low, Close, Adj Close, Volume`

## Datasets Used

- FAANG Complete Stock Data — kaggle.com/datasets/aayushmishra1512/faang-complete-stock-data
- Historical Stock Price of 10 Popular Companies — kaggle.com/datasets/suddharshan/historical-stock-price-of-10-popular-companies

## 4 Insights

| # | Chart | Insight |
|---|-------|---------|
| 1 | Normalized Price Growth | Tesla grew 20x from its base; most FAANG companies 3–6x |
| 2 | Avg Daily Trading Volume | Apple trades in 10x more volume than most other companies |
| 3 | Daily Volatility (30d rolling) | Tesla & Zoom are 3–4x more volatile than Walmart or Apple |
| 4 | Annual Return % | Tesla's 2020 return (~743%) is a once-in-a-decade outlier |
