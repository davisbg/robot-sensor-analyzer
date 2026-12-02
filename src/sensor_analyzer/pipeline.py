from sensor_analyzer.reader import read_sensor_data
from sensor_analyzer.validator import validate_sensor_data
from sensor_analyzer.analysis import (group_readings_by_sensor, calculate_sensor_statistics)
from sensor_analyzer.anomaly_detector import (detect_anomalies, SENSOR_THRESHOLDS)
from sensor_analyzer.report import generate_text_report

def run_pipeline(file_path) :
    # Read CSV data
    readings = read_sensor_data(file_path)

    # Validate Readings
    valid_records, invalid_records = validate_sensor_data(readings)


    # Combine valid readings by sensor
    grouped_readings = group_readings_by_sensor(valid_records)


    # Calculate sensor statistics
    sensor_statistics = calculate_sensor_statistics(grouped_readings)


    # Detect anomalies
    anomaly_records = detect_anomalies(valid_records, SENSOR_THRESHOLDS)

    report = generate_text_report(valid_records, invalid_records, sensor_statistics, anomaly_records)


    return report


