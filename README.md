# Robot Sensor Analyzer

## Project Overview

I created this project to develop a Python application that can read, validate, and analyze robotic sensor data.

The original goal was to build a reusable tool that I could eventually integrate into one of my own robotics projects. That project will use LiDAR, ultrasonic, and temperature sensors, with ROS 2 handling communication between the robot's components. I wanted to develop an application that could process the data from these sensors, identify errors or unusual measurements, and make the results easier to analyze.

The application currently reads sensor measurements from CSV files. I designed the processing pipeline so that additional data sources and features can be incorporated without having to rewrite the existing analysis functionality.

## Features

- **CSV Data Ingestion:** Reads sensor measurements from CSV files and organizes each row into a Python dictionary.
- **Data Validation:** Checks timestamps, sensor IDs, sensor types, measurement values, units, and required fields.
- **Invalid Data Handling:** Preserves invalid records and stores information about why each record failed validation.
- **Sensor Grouping:** Organizes valid measurements by sensor ID.
- **Statistical Analysis:** Calculates the number of measurements, mean, minimum, and maximum for each sensor.
- **Anomaly Detection:** Compares measurements against configurable minimum and maximum thresholds.
- **Report Generation:** Generates a text report containing processing summaries, sensor statistics, detected anomalies, and validation errors.

## Installation and Setup

### Requirements

- Python 3.13 or newer
- Git

### Clone the Repository

```bash
git clone https://github.com/davisbg/robot-sensor-analyzer.git
cd Robot-Sensor-Analyzer
```

### Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### Install the Application

```bash
python -m pip install -e .
```

The application currently has no external runtime dependencies.

## Input Data

The application currently accepts sensor measurements in CSV format.

Each CSV file must contain the following columns:

| Column | Description | Example |
|---|---|---|
| timestamp | Time the measurement was recorded, using ISO format | 2026-11-09T10:00:00 |
| sensor_id | Unique identifier for the sensor | S01 |
| sensor_type | Type of sensor | lidar |
| value | Sensor measurement | 2.45 |
| unit | Unit of measurement | m |

### Example CSV

```csv
timestamp,sensor_id,sensor_type,value,unit
2026-11-09T10:00:00,S01,lidar,2.45,m
2026-11-09T10:00:10,S02,ultrasonic,1.20,m
2026-11-09T10:00:20,S03,temperature,24.50,C
```

The current sensor configuration contains three sensors:

| Sensor ID | Sensor Type | Unit |
|---|---|---|
| S01 | LiDAR | m |
| S02 | Ultrasonic | m |
| S03 | Temperature | C |

These sensor definitions are currently stored in `validator.py`.

## How the Application Works

The application processes sensor measurements through several stages.

### 1. Reading the CSV File

The `reader.py` module uses Python's built-in `csv` library to read the input file.

Each row is converted into a dictionary and stored in a list. At this stage, the measurement values are still strings because that is how CSV data is initially read.

### 2. Validating the Data

The `validator.py` module checks each measurement to make sure it contains the required information.

It checks:
- Required and unexpected fields.
- Empty or missing values.
- Timestamp formatting.
- Sensor IDs, types, and units.
- Whether measurement values can be converted to numbers.
- Whether measurement values are finite numbers.

Valid readings are copied into a separate list, with their measurement values converted to floats.

Invalid readings are preserved along with a list of errors explaining what went wrong. This allows the original data to be inspected rather than simply discarded.

### 3. Grouping and Analyzing Measurements

The `analysis.py` module organizes valid measurements by sensor ID.

It then calculates the following statistics for each sensor:
- Measurement count.
- Mean.
- Minimum.
- Maximum.

### 4. Detecting Anomalies

The `anomaly_detector.py` module compares each valid measurement against the thresholds configured for its sensor.

A measurement is flagged if it falls below the minimum or exceeds the maximum threshold.

Anomalous measurements are still considered valid records. They are not removed from the dataset and are included in the statistical analysis.

### 5. Generating the Report

Finally, `report.py` combines the results from the previous stages into a text report.

The report includes:
- Total, valid, invalid, and anomalous record counts.
- Statistics for each sensor.
- Details about detected anomalies.
- Validation errors for invalid records.

The `pipeline.py` module connects all these stages together through the `run_pipeline()` function.

## Internal Data Structures

I use Python dictionaries and lists to organize the sensor measurements and processing results.

### Valid Records

Each valid measurement is stored as a dictionary containing the original sensor information. The measurement value is converted to a float during validation.

```python
{
    'timestamp': '2026-11-09T10:00:00',
    'sensor_id': 'S01',
    'sensor_type': 'lidar',
    'value': 2.45,
    'unit': 'm'
}
```

All valid records are stored together in a list.

### Invalid Records

If a measurement fails validation, the original record is preserved along with the errors that were found.

```python
{
    'sensor_id': 'S01',
    'record': {
        'timestamp': 'not-a-timestamp',
        'sensor_id': 'S01',
        'sensor_type': 'lidar',
        'value': '2.45',
        'unit': 'm'
    },
    'errors': [
        {
            'type': 'invalid_timestamp',
            'field': 'timestamp',
            'message': "Invalid isoformat string: 'not-a-timestamp'"
        }
    ]
}
```

The `errors` field is a list because a single record can contain multiple validation errors.

### Grouped Sensor Readings

Valid measurements are grouped into a dictionary using the sensor ID as the key.

```python
{
    'S01': [
        {
            'sensor_id': 'S01',
            'sensor_type': 'lidar',
            'value': 2.45,
            'unit': 'm'
        },
        {
            'sensor_id': 'S01',
            'sensor_type': 'lidar',
            'value': 3.12,
            'unit': 'm'
        }
    ]
}
```

Each sensor ID points to a list containing its measurements.

### Sensor Statistics

The statistics for each sensor are stored in another dictionary.

```python
{
    'S01': {
        'sensor_type': 'lidar',
        'unit': 'm',
        'count': 18,
        'mean': 11.03,
        'min': 0.10,
        'max': 55.00
    }
}
```

### Anomaly Records

Anomalies are stored in a list of dictionaries containing the original measurement, the reason it was flagged, and the threshold that was exceeded.

```python
{
    'sensor_id': 'S01',
    'record': {
        'sensor_id': 'S01',
        'sensor_type': 'lidar',
        'value': 55.0,
        'unit': 'm'
    },
    'reason': 'above_maximum',
    'limit': 50.0
}
```

## Example Output

The application generates a text report with four main sections.

An example processing summary looks like this:

```text
PROCESSING SUMMARY
Total records:       64
Valid records:       54
Invalid records:     10
Detected anomalies:  6
```

The report also includes sensor statistics, individual anomaly details, and validation errors.

## Adding Extensions

I designed the application so that additional functionality can be added without having to rewrite the existing processing modules.

The general idea is to reuse the data structures already produced by the application and add new functionality that works with those results.

### Adding a Visualization Extension

For example, a Matplotlib extension could use the sensor statistics and grouped measurements to generate graphs.

Some possible visualizations include:
- Sensor measurements over time.
- Measurement distributions.
- Minimum and maximum threshold comparisons.
- Detected anomalies.

The visualization code could be placed in its own module and called after the existing analysis and anomaly detection stages.

This would allow the application to generate graphs without changing how the data is read, validated, or analyzed.

### Adding a New Data Source

Another possible extension is adding support for ROS 2 sensor topics.

A new reader could receive measurements from ROS 2 and convert them into the same dictionary structure currently produced by the CSV reader.

The existing validation, analysis, anomaly detection, and reporting modules could then be reused.

## Running the Application

After installing the package and activating the virtual environment, run the following command from the project root:

```bash
python -c "from sensor_analyzer.pipeline import run_pipeline; print(run_pipeline('data/sample_readings.csv'))"
```

To use a different CSV file, replace the file path with the location of your dataset.

## Running Tests

The project uses Python's built-in `unittest` framework.

To run the complete test suite:

```bash
python -m unittest discover -s tests -v
```

The current test structure contains 65 tests covering CSV ingestion, validation, analysis, anomaly detection, report generation, and pipeline integration.

## Documentation Acknowledgment

This README was created with help from ChatGPT.
