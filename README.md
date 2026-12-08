# Travel Expense Manager

A full-stack, modular web application built with **Python**, **Django**, **SQLite**, **Pandas**, **NumPy**, **Plotly**, and **Scikit-learn** to record, categorize, analyze, monitor, and predict travel expenses directly in **Google Chrome**.

> **Credits:** Developed by **Prajwal Gorde
> ** as a modular, full-stack MCA Semester 1 project combining relational SQLite persistence, interactive analytics, and Machine Learning budget estimation.

---

## 1. Project Introduction & Problem Statement

### Introduction
Travellers (whether students, families, or business professionals) frequently struggle to track expenses across multiple trips, payment modes, and spending categories. Receipts get scattered, budgets are exceeded without warning, and estimating the cost of a new trip relies on guesswork.

### Problem Statement
Manual spreadsheets or static note-taking apps lack relational integrity, automated expense categorization, real-time budget threshold alerts, interactive multi-period analytics, and data-driven budget forecasting. **Travel Expense Manager** solves these problems in an intuitive, self-contained web dashboard backed by a normalized SQLite database.

---

## 2. Project Objectives & Scope

### Objectives
- Provide a unified Django web dashboard running in Google Chrome for end-to-end trip and expense tracking.
- Enforce relational data consistency in SQLite using primary keys, foreign keys, `CHECK` constraints, and input validation.
- Automatically categorize expense descriptions into 8 standard travel categories.
- Monitor trip budgets in real time with proactive **80% warning** and **100% over-budget** alerts.
- Generate interactive Daily, Weekly, Monthly, Trip-wise, Category-wise, and Payment-method reports with CSV export.
- Train and evaluate regression models (`LinearRegression` and `RandomForestRegressor`) to estimate budgets for future trips alongside manually planned budgets.

### Scope
- Multi-profile traveller support (`users` table) with customizable currency and monthly travel allowance.
- Full CRUD operations for Trips, Expenses, and Saved Budget Predictions.
- Sample demonstration dataset (`data/sample_data.csv`) with 151 realistic records across 26 trips for immediate testing and ML baseline demonstration.
- Designed for local execution on Windows using VS Code (no external cloud database or heavy frontend server required).

---

## 3. Technology Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Language** | Python 3.12+ | Core application logic, OOP/modular scripts, datetime handling |
| **Frontend & Web Framework** | Django 5, HTML, CSS, JavaScript | Multi-page web dashboard, forms, session profiles, live auto-categorization, and CSV download |
| **Database** | SQLite (`sqlite3`) | Relational storage (`users`, `trips`, `expenses`, `budget_predictions`) |
| **Data Analysis** | Pandas, NumPy | DataFrames, groupby aggregations, KPI and variance calculations |
| **Visualization** | Plotly (`express`, `graph_objects`) | Interactive donut, bar, area, and comparison charts |
| **Machine Learning** | Scikit-learn, Joblib | Preprocessing pipelines, Linear Regression, Random Forest, evaluation & serialization |
| **IDE** | Visual Studio Code | Code editing, integrated terminal, testing, and debugging |

---

## 4. System Requirements

### Software Requirements
- **Operating System:** Windows 10 / 11 (or macOS / Linux)
- **Python:** Python 3.10 – 3.12 (with `sqlite3` standard library enabled)
- **IDE:** Visual Studio Code (with Python extension)
- **Browser:** Google Chrome, Microsoft Edge, or Mozilla Firefox
- **Python Libraries:** `Django`, `pandas`, `numpy`, `plotly`, `scikit-learn`, `joblib` (see `requirements.txt`)

### Hardware Requirements
- **Processor:** Dual-core 2.0 GHz or higher (Intel Core i3 / AMD Ryzen 3 or above)
- **RAM:** Minimum 4 GB (8 GB recommended)
- **Storage:** Minimum 500 MB free disk space
- **Display:** 1280 × 720 resolution or higher

---

## 5. Project Architecture & Folder Structure

The project follows a clean **4-layer modular architecture**:
1. **Presentation & Web Layer (`travel_django/`, `tracker/`)**: Django URLs, views, HTML templates, responsive CSS/JS, and Plotly visualizations.
2. **Business Logic & Analytics Layer (`utils/`)**: Input validation, rule-based auto-categorization, KPI calculation, and Pandas aggregations.
3. **Machine Learning Layer (`ml/`)**: Feature engineering, Scikit-learn `Pipeline` + `ColumnTransformer`, model comparison, and prediction inference.
4. **Data Persistence Layer (`database/`, `data/`)**: SQLite connection context manager, schema initialization (`PRAGMA foreign_keys = ON`), and parameterized CRUD functions.

```text
travel_expense_manager/
│
├── manage.py                     # Django CLI management entry point
├── launch_in_chrome.py           # Starts Django server and opens Google Chrome
├── run_app.bat                   # One-click Windows launcher for Chrome
├── requirements.txt              # Python package dependencies
├── README.md                     # Complete project documentation
├── .gitignore                    # Git ignore rules
│
├── travel_django/                # Django project configuration (settings, urls, wsgi/asgi)
├── tracker/                      # Main Django app (views, templates, static, charts, tests)
├── app.py                        # Legacy Streamlit entry point (optional)
│
├── database/
│   ├── __init__.py
│   ├── db_connection.py          # Context manager & parameterized query executor
│   └── db_setup.py               # Schema creation, sample seeding, and CRUD operations
│
├── modules/                      # Legacy Streamlit module views (optional)
│
├── utils/
│   ├── __init__.py
│   ├── calculations.py           # Pandas & NumPy aggregations and ML feature prep
│   ├── validation.py             # Input & date validation functions
│   └── helpers.py                # Currency formatting, keyword categorizer, alert badges
│
├── ml/
│   ├── __init__.py
│   ├── train_model.py            # Scikit-learn training, evaluation & model persistence
│   ├── predict_budget.py         # Inference + graceful fallback for insufficient data
│   ├── model.pkl                 # Serialized best regression pipeline
│   └── model_metadata.json       # Held-out test metrics & training metadata
│
├── data/
│   ├── sample_data.csv           # 151 sample travel expense records
│   └── travel_expenses.db        # SQLite database (auto-created on startup)
│
├── tests/
│   └── test_app.py               # Core unit & integration test suite
│
└── docs/
    ├── MCA_PROJECT_REPORT.md     # Full MCA Semester 1 Project Report
    ├── PPT_OUTLINE.md            # Slide-by-slide presentation deck outline
    ├── TEST_CASES.md             # Formal test cases and expected outputs
    └── VIVA_QUESTIONS.md         # 32 MCA Viva questions and answers
```

---

## 6. Database Design (SQLite)

Foreign keys are enforced on every connection via `PRAGMA foreign_keys = ON;`.

1. **`users`**: `user_id (PK)`, `full_name`, `email (UNIQUE)`, `preferred_currency`, `monthly_travel_limit`, `created_at`
2. **`trips`**: `trip_id (PK)`, `user_id (FK -> users.user_id ON DELETE CASCADE)`, `trip_name`, `destination`, `destination_category`, `start_date`, `end_date (CHECK end_date >= start_date)`, `num_travellers`, `travel_purpose`, `estimated_budget (CHECK > 0)`, `status`, `created_at`
3. **`expenses`**: `expense_id (PK)`, `trip_id (FK -> trips.trip_id ON DELETE CASCADE)`, `expense_date`, `description`, `category`, `amount (CHECK > 0)`, `payment_method`, `notes`, `created_at`
4. **`budget_predictions`**: `prediction_id (PK)`, `user_id (FK -> users.user_id ON DELETE CASCADE)`, `trip_id (FK -> trips.trip_id ON DELETE SET NULL)`, `destination_category`, `travel_purpose`, `duration_days`, `num_travellers`, `user_entered_budget`, `predicted_budget`, `model_name`, `r2_score`, `mae_score`, `created_at`

---

## 7. Application Modules Overview

- **Module 1 – Dashboard (`modules/dashboard.py`)**: Displays Total Travel Expenditure, Number of Trips, Expenses This Month, Average Expense per Trip, Remaining Travel Budget, interactive Plotly charts, and recent transactions.
- **Module 2 – Trip Management (`modules/trip_management.py`)**: Create, filter, inspect, update, and safely delete trips (with confirmation checkbox).
- **Module 3 & 4 – Expense Management & Categorization (`modules/expense_management.py`)**: Full expense CRUD plus keyword-based automatic classification into 8 categories (`Transportation`, `Accommodation`, `Food`, `Shopping`, `Entertainment`, `Activities`, `Medical`, `Other`) and category-wise Plotly analysis.
- **Module 5 – Budget Management (`modules/budget_management.py`)**: Per-trip utilization progress bars, budget updates, and prominent alerts when utilization reaches **80%** (Warning) or **100%+** (Exceeded).
- **Module 6 – Reports & Analytics (`modules/reports.py`)**: Daily, Weekly, Monthly, Trip-wise, Category-wise, and Payment-method reports, Highest Spending Category, Average Daily Travel Spend, and 1-click CSV downloads.
- **Module 7 – ML Budget Prediction (`modules/prediction.py`)**: Predicts trip budgets using Scikit-learn regression, displays planned vs. predicted variance, logs predictions to SQLite, and handles insufficient data gracefully.

---

## 8. Machine Learning Methodology

1. **Dataset Note:** On first launch, the database loads **151 sample expense records across 26 trips** from `data/sample_data.csv`. These records serve as a starting baseline and are replaced or augmented as you log real trips.
2. **Feature Engineering (`prepare_ml_training_dataframe`)**: Aggregates expenses by trip (`total_spent`) and extracts `duration_days`, `num_travellers`, `destination_category`, `travel_purpose`, and `historical_avg_daily_per_person` (computed chronologically as an expanding prior mean to prevent data leakage).
3. **Preprocessing**: `ColumnTransformer` applying `SimpleImputer` + `StandardScaler` to numeric features and `SimpleImputer` + `OneHotEncoder(handle_unknown='ignore')` to categorical features.
4. **Model Training & Evaluation (`ml/train_model.py`)**: Splits trip records into train/test sets (`80/20`, `random_state=42`), trains both **Linear Regression** and **Random Forest Regressor**, computes actual held-out **R²**, **MAE**, **RMSE**, and **5-Fold CV MAE**, selects the lower-MAE model, and persists `ml/model.pkl` + `ml/model_metadata.json`.
5. **Graceful Insufficient-Data Handling**: If fewer than 8 trips with recorded expenses exist in SQLite, ML training is skipped and `predict_trip_budget()` transparently provides a rule-of-thumb heuristic baseline with an explicit warning rather than fabricating accuracy.
6. **Disclaimer**: All predictions are statistical estimates, not guaranteed travel prices.

---

## 9. Installation & Execution Instructions (Windows + VS Code)

1. Open the project folder (`travel_expense_manager`) in **VS Code**.
2. Open the VS Code Integrated Terminal (`Ctrl + ~`).
3. *(Recommended)* Create and activate a virtual environment using Python 3.12:
   ```powershell
   py -3.12 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
4. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
5. *(Optional)* Train the ML model manually from the CLI (also runs automatically on first launch):
   ```powershell
   python -m ml.train_model
   ```
6. Run the automated test suites:
   ```powershell
   python manage.py test tracker -v 2
   python -m unittest discover -s tests -v
   ```
7. Launch the Django web application in Google Chrome (or double-click `run_app.bat`):
   ```powershell
   python launch_in_chrome.py
   ```
   *(Or run `python manage.py runserver` and open `http://127.0.0.1:8000/` in Google Chrome.)*

---

## 10. Credits & Future Enhancements

- **Developed by:** Prajwal Gorde (collaborative software architecture, Django web interface, analytics, and ML pipeline).
- Multi-currency live exchange rate conversion via REST API.
- OCR receipt scanning (`pytesseract`) to extract amounts and dates from uploaded bills.
- User authentication with hashed passwords (`bcrypt`) for multi-user deployment.
- PDF trip itinerary and expense summary export.
- Group expense splitting and settlement tracking among co-travellers.
