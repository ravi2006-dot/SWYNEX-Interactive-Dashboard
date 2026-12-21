# SWYNEX Internship — Task 3: Interactive Dashboard

## Project
**Titanic Passenger Survival Analysis Dashboard**

This is an interactive dashboard built with Python, Streamlit, Pandas and Plotly. It reads the cleaned Titanic CSV from Task 1 and displays KPIs, charts and filters.

## Features
- Total passengers, survivors, survival rate and average age KPIs
- Survival distribution
- Survival rate by gender
- Survival rate by passenger class
- Age distribution by survival outcome
- Passenger distribution by embarkation port
- Sidebar filters for gender, class, port and age
- Filtered data table and CSV download

## Requirements
- Python 3.9 or newer
- VS Code (recommended)
- Cleaned Titanic CSV from Task 1

## Run locally
1. Extract this ZIP file.
2. Open the `SWYNEX-Interactive-Dashboard` folder in VS Code.
3. Open Terminal → New Terminal.
4. (Optional) Create and activate a virtual environment:

   Windows PowerShell:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

5. Install packages:
   ```bash
   pip install -r requirements.txt
   ```

6. Start the dashboard:
   ```bash
   streamlit run app.py
   ```

7. A browser tab opens. Upload your `titanic_cleaned.csv` using the file uploader in the left sidebar.

## Expected columns
The dashboard requires a survival column named `Survived` (0 = did not survive, 1 = survived). It can detect common variants of:
- `Sex` or `Gender`
- `Pclass`, `PassengerClass` or `Class`
- `Age`
- `Embarked` or `EmbarkationPort`

The dashboard will still run if optional chart columns are missing, but some charts will be unavailable.

## GitHub submission
Create a **public** repository named `SWYNEX-Interactive-Dashboard`. Upload:
- `app.py`
- `requirements.txt`
- `README.md`
- `screenshots/dashboard_preview.png` (add your own screenshot after running the app)

Do not upload private or unrelated files. You may include your cleaned CSV if it is permitted by your internship instructions.

## Screenshot
After the dashboard is running and your CSV is loaded, take a screenshot and save it as `screenshots/dashboard_preview.png`.

## Important
This ZIP does not contain a fabricated Titanic dataset. Use your actual cleaned CSV from Task 1 so that the displayed results match your analysis.
