# Transit Delays Data Quality Pipeline

I take public transit a lot. My commute to college is pretty long, and I also travel across Toronto for other stuff, so delays are something I deal with all the time. I wanted to work with that kind of data and build something that checks how reliable the data is before it gets analyzed.

## What it does

* Reads real TTC bus delay data from a CSV file.
* Runs data quality checks and separates rejected records with the reason each one was rejected.
* Stores the processed data in a SQLite database.
* Detects days with unusually high or low average delays using Z-scores.
* Displays the results on a React dashboard through a Flask API.

## About the data

The project uses real TTC bus delay data from the City of Toronto Open Data portal.

I originally used generated data from make_data.py to test the pipeline by introducing errors on purpose. After testing, I switched to the real TTC dataset and updated the pipeline to handle its column names.

Data source: TTC Bus Delay Data – Toronto Open Data

## Data quality checks

* Missing route
* Invalid date
* Non-numeric delay values
* Potential duplicate records
* Delays exceeding 300 minutes
* Anomaly detection using an absolute Z-score greater than 3

The 300-minute cutoff is a threshold I chose for this project, not an official TTC rule. Delays above this threshold are not necessarily incorrect.

## Results

Metric	Result
Total records processed	112,771
Clean records	109,958
Rejected records	2,813
Data quality pass rate	97.51%
Anomalous days	10

Rejected records

Reason	Records
Missing route	1,383
Delays exceeding 300 minutes	951
Potential duplicates	479

## Dashboard
![TTC Data Quality Dashboard](screenshots/dashboard.png)
The dashboard displays the total number of records, clean and rejected records, data quality pass rate, daily average delays, anomaly markers and a sample of rejected records.

## How to run

Install the required dependencies:

python3 -m pip install -r requirements.txt

Make sure the TTC dataset is saved as raw_delays.csv in the project folder.

Run the data pipeline:

python3 pipeline.py

Start the Flask application:

python3 app.py

Then open http://127.0.0.1:5000 in your browser.

Do not run make_data.py unless you want to test with generated data, as it will overwrite the real CSV file.

## Built with

* Python
* Pandas
* SQLite
* Flask
* React
* HTML and CSS

## Notes

I used SQLite to keep the project simple and easy to run without setting up a separate database server.

The duplicate check is based on selected columns, so flagged records are potential duplicates rather than confirmed duplicates.

The dashboard results are generated from the processed dataset and will change when new data is added and the pipeline is run again.
