# 🌊 Sea Level Predictor

This project is part of the **freeCodeCamp Data Analysis with Python** certification. It analyzes historic global sea level data and uses linear regression to forecast changes through the year 2050.

---

## 📁 Dataset

- Source: [EPA Sea Level Data](https://raw.githubusercontent.com/freeCodeCamp/boilerplate-sea-level-predictor/main/epa-sea-level.csv)
- Covers years 1880 to recent, using **CSIRO Adjusted Sea Level** measurements

---

## 📈 Visual Output

Generates a single visualization showing:
- **Scatter plot** of measured sea level rise
- **Red line**: Best fit line using full dataset (1880–2019) extrapolated to 2050
- **Green line**: Best fit line using data from 2000 onward, extrapolated to 2050

Saved automatically as:
- `sea_level_plot.png`

---

## 🧪 Regression Breakdown

- **Library**: `scipy.stats.linregress`
- Two regressions:
  1. Full historical data (1880–2019)
  2. Recent data only (2000–latest)

These models offer insight into long-term trends and recent acceleration of sea level rise.

---

## 🧰 Technologies Used

- Python 3.13  
- pandas  
- matplotlib  
- scipy  
- unittest (for testing)

---

## 🚀 How to Run

### Generate Plot
```bash
python main.py
