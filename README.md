# Restaurant Delivery Analytics

A small analytics dashboard for restaurant delivery data. It loads data from a local SQLite database, computes KPIs, and presents interactive charts plus a downloadable PDF report.

## Features
- Streamlit dashboard with overview KPIs, driver performance, delivery-time patterns, and menu item popularity
- ETL-style analytics in Pandas for driver efficiency, delivery times, and item popularity
- One-click PDF report export

## Project Structure
- `app.py` - Streamlit dashboard UI and interaction
- `etl.py` - Data loading and analytics helpers
- `report_generator.py` - PDF report generation logic
- `restaurant.db` - SQLite database with source tables
- `seed_data.sql` - Optional seed script for the database
- `test_etl.py` - Quick console checks for analytics outputs
- `test_connection.py` - SQLite table listing sanity check

## Setup
Create and activate a virtual environment, then install dependencies:

```sh
python -m venv venv
source venv/bin/activate
pip install streamlit pandas reportlab
```

## Run the Dashboard
```sh
streamlit run app.py
```

## Run Analytics Checks
```sh
python test_etl.py
```

## (Optional) Reseed the Database
If you want to reset the database using the seed script:

```sh
sqlite3 restaurant.db < seed_data.sql
```

## Notes
- The app expects the database file to be named `restaurant.db` in the project root.
- PDF reports are generated in-memory and downloaded from the Reports page in the app.
