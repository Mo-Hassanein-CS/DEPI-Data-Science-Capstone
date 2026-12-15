# ⚡ Predictive Analytics for Egypt’s Energy

**National Grid Performance, Physics-Informed Thermal Efficiency Modeling & 2030 Demand and Energy Trade Forecasting**

> **Program:** Digital Egypt Pioneers Initiative (DEPI) – رواد مصر الرقمية · **Track:** Data Science  
> **Implementing Company:** ITC — Information Technology Colleague · **Group:** `ITC_GHR5_AIS4_S1` · **Year:** 2026  
> **Supervised By:** Eng. Sarah Abdel Moati

![Project Infographic](./Egypt_Electricity_Infographic.png)

---

## 1. Project Overview

Over the past decade, Egypt’s electricity sector—overseen by the **Egyptian Electricity Holding Company (EEHC)**—has nearly doubled its installed generation capacity while navigating rising domestic demand, a thermal efficiency plateau, and renewed energy import deficits.

This end-to-end Data Science capstone integrates **13+ years of official EEHC plant, generation, and consumption records** with **World Bank macroeconomic energy indicators** to:
- Clean, standardize, and enrich multi-year electricity datasets (`21` engineered KPIs).
- Deliver a **6-page interactive web dashboard** with live KPIs, plant diagnostics, sectoral consumption breakdowns, and an **EEHC 2024–2025 electricity bill calculator**.
- Forecast **national energy imports & fuel trade**, **electricity demand & end-user sales**, and **thermal fleet fuel savings** through **2030**.

### Key Highlights (FY 2024–2025 & 2030 Projections)
| Metric | Value | Context |
| :--- | :---: | :--- |
| **Installed Capacity** | `60.82 GW` | FY `2024–25` (`13.07%` renewable share) |
| **Domestic Electricity Sales** | `187.00 TWh` | FY `2024–25` across 6 end-user sectors |
| **Demand Forecast (FY 2029–30)** | `272.5 – 284.4 TWh` | Recursive Linear SVR (`1.57%` MAPE) & XGBoost (`1.68%` MAPE) |
| **Physics-Informed Fuel Model** | `R² = 0.999` | `11.61 kTOE` MAE (`86%` lower error than direct fuel regression) |
| **FY 2024–25 Excess Fuel Burn** | `767.4 kTOE` | `86.9%` concentrated in the Top 10 thermal power plants |
| **2030 Cumulative Fuel Savings** | `5.83 Million TOE` | `+0.5%/yr` fleet thermal efficiency upgrade (`49.77% → 52.27%`) |

---

## 2. Project Structure

```text
Final Project - Egypt Electricity/
├── data/
│   ├── nominal_actual.csv                                              # Raw EEHC installed vs. actual capacity
│   ├── nominal_actual_cleaned.csv                                      # Cleaned capacity dataset (903 × 6)
│   ├── nominal_actual_features.csv                                     # Engineered capacity features (903 × 18)
│   ├── statistics.csv                                                  # Raw EEHC generation & thermal stats
│   ├── statistics_cleaned.csv                                          # Cleaned plant statistics (895 × 15)
│   ├── statistics_features.csv                                         # Engineered generation features (895 × 24)
│   ├── eehc_electricity_sales_by_use_2011_2025.csv                     # EEHC sales across 6 sectors (84 × 3)
│   └── africa-world-bank-energy-and-mining-indicators-for-egypt-arab-rep.csv
├── notebooks/
│   ├── 01_nominal_actual_cleaned.ipynb                                 # Plant name unification & FY 12–13 ratio imputation
│   ├── 02_statistics_cleaned.ipynb                                     # Summary filtering, physics formulas & interpolation
│   ├── 03_feature_engineering.ipynb                                    # 12 capacity + 9 generation engineered features
│   ├── 04_visualisation.ipynb                                          # 18 exploratory visualizations (FY 2012–25)
│   ├── 05_dashboard.ipynb                                              # 6-page interactive Plotly/ipywidgets dashboard
│   └── 06_modeling.ipynb                                               # Unified 3-problem modeling & 2030 forecasting
├── dashboard/
│   ├── index.html                                                      # Standalone interactive web dashboard
│   ├── data.js                                                         # Pre-aggregated JSON/JS data bundle
│   └── build_data.py                                                   # Script to rebuild data.js from CSVs
├── Egypt_Electricity_Presentation.pptx                                 # 30-slide graduation presentation
├── Egypt_Electricity_Infographic.png                                   # 1920×1080 project infographic
├── Project Documentation.gdoc                                          # Full 6-chapter project documentation
└── README.md
```

---

## 3. Datasets Used

| Dataset | Source | Shape | Time Coverage | Description |
| :--- | :--- | :---: | :---: | :--- |
| `nominal_actual.csv` | [EEHC](http://www.moee.gov.eg/test_new/report.aspx) | `909 × 6` | FY `2012–13` to `2024–25` | Plant-level nominal vs. actual capacity across 95 stations & 7 technologies. |
| `statistics.csv` | [EEHC](http://www.moee.gov.eg/test_new/report.aspx) | `1,020 × 15` | FY `2012–13` to `2024–25` | Generation, sent-out energy, fuel consumption, thermal efficiency, load & availability. |
| `eehc_electricity_sales_by_use_2011_2025.csv` | [EEHC](http://www.moee.gov.eg/test_new/report.aspx) | `84 × 3` | FY `2011–12` to `2024–25` | Annual domestic electricity sales (GWh) across 6 end-user sectors. |
| `africa-world-bank-energy-and-mining-indicators-for-egypt-arab-rep.csv` | [World Bank / HDX](https://huggingface.co/datasets/electricsheepafrica/africa-world-bank-energy-and-mining-indicators-for-egypt-arab-rep) | `1,195 × 9` | `1965–2024` | Long-format national energy & mining indicators (net energy imports & fuel trade shares). |

---

## 4. Key Problems Addressed & Modeling Results (`06_modeling.ipynb`)

1. **Problem 1 — National Energy Imports & Fuel Trade Forecast (to 2030):**
   - Evaluates `Naive`, `Linear Trend`, and `Ridge (Trend + Lags)` via a causal 5-year 1-step-ahead backtest.
   - Compares **Baseline (BAU)** vs. **Policy Relief** (`−1.5 pp/yr` imports, `+2.0 pp/yr` trade gap from `2026`): net imports fall from `29.78%` (BAU) to `22.28%` (Relief), flipping the fuel trade gap from `−6.10 pp` to `+3.90 pp` by `2030`.
2. **Problem 2 — National Electricity Demand & End-User Sales (to FY 2029–2030):**
   - Strictly recursive 4-year backtest: **Linear SVR (`1.57%` MAPE)** vs. **Differenced XGBoost (`1.68%` MAPE)**.
   - Projects sent-out energy reaching `272.5 – 284.4 TWh` and end-user sales reaching `210.5 TWh` by FY `2029–30`, with implied grid losses rising from `51.51 TWh` (`21.39%`) to `61.98 TWh` (`22.75%`).
3. **Problem 3 — Thermal Power Efficiency, Fuel-Waste Audit & 2030 Savings:**
   - Cleans active thermal records to `677` plant-years (`K = 8,774.12`). Predicting bounded `Thermal Efficiency (%)` first and converting via `Fuel = Generation × (K / Efficiency) / 1000` achieves **`R² = 0.999`** and **`MAE = 11.61 kTOE`** (Test `2022–2024`).
   - Peer-benchmark audit ranks FY `2024–25` fuel-wasting stations (`767.4 kTOE` total excess; **Top 10 = `86.9%`**, led by *Ain Sokhna* and *South Helwan*) and quantifies **`5.83 Million TOE`** in cumulative fuel savings through FY `2029–30` under a `+0.5%/yr` upgrade scenario.

---

## 5. Interactive Web Dashboard

The `dashboard/` folder contains a standalone, zero-backend web version of `05_dashboard.ipynb` featuring **6 interactive views**:
- **Overview** · **Capacity & Renewables** · **Generation & Delivery** · **Plant Performance** · **Electricity Consumption** · **Tariffs & Bills** (EEHC schedule through 30 June 2025).

- **Local Preview:** Double-click `dashboard/index.html` in any browser.
- **Regenerate Data Bundle:**
  ```bash
  python dashboard/build_data.py
  ```
- **Live Deployment:** Deployed from the `dashboard-web` branch.

---

## 6. Tools & Technologies

`Python` · `Pandas` · `NumPy` · `Scikit-Learn` · `XGBoost` · `Plotly` · `Matplotlib` · `Seaborn` · `Jupyter Notebook` · `HTML / CSS / JavaScript`

---

## 7. Team Members

| # | Name | Role |
| :-: | :--- | :--- |
| 01 | **Mohamed Hassanein** | Team Leader · ML Engineer |
| 02 | **Abdulrahman Fawzy** | Data Analyst · Data Collection |
| 03 | **Yassin Gamal** | Feature Engineering |
| 04 | **Youssef Ghanima** | EDA & Visualization |
| 05 | **Menna Essam** | Data Cleaning |
| 06 | **Mariem El Beialy** | Feature Engineering |

**Training Supervisor:** Eng. Sarah Abdel Moati  
**Initiative:** DEPI (Digital Egypt Pioneers Initiative) – رواد مصر الرقمية · **Implementing Company:** ITC
