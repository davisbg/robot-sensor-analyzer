def generate_text_report(
    valid_records,
    invalid_records,
    sensor_statistics,
    anomaly_records
):
    total_records = len(valid_records) + len(invalid_records)
    valid_count = len(valid_records)
    invalid_count = len(invalid_records)
    anomaly_count = len(anomaly_records)

    report = f"""
        ========================================
               ROBOT SENSOR ANALYSIS REPORT
        ========================================

        PROCESSING SUMMARY
        Total records:       {total_records}
        Valid records:       {valid_count}
        Invalid records:     {invalid_count}
        Detected anomalies:  {anomaly_count}

        SENSOR STATISTICS
    """

    if len(sensor_statistics) == 0:
         report += "No sensor statistics available.\n"
    else:
        for sensor_id, statistic in sensor_statistics.items():
            report += f"""
                Sensor: {sensor_id} ({statistic['sensor_type']})
                    Measurements: {statistic['count']}
                    Mean: {statistic['mean']:.2f} {statistic['unit']}
                    Minimum: {statistic['min']:.2f} {statistic['unit']}
                    Maximum: {statistic['max']:.2f} {statistic['unit']}
            """

    report += "\nANOMALY DETAILS\n"

    if len(anomaly_records) == 0:
        report += "No anomalies detected.\n"
    else:
        for anomaly in anomaly_records:
            reading = anomaly['record']
            if anomaly['reason'] == 'above_maximum':
                reason = 'Above maximum threshold'
            else:
                reason = 'Below minimum threshold'
            report += f"""
                Sensor: {anomaly['sensor_id']} ({reading['sensor_type']})
                Reading: {reading['value']:.2f} {reading['unit']}
                Reason: {reason}
                Threshold: {anomaly['limit']:.2f} {reading['unit']}
            """

    report += "\nVALIDATION ERRORS\n"

    if len(invalid_records) == 0:
        report += "No validation errors.\n"
    else:
        for index, invalid_record in enumerate(invalid_records, start=1):
            report += f"""
                Invalid Record {index}
                Sensor ID: {invalid_record['sensor_id']}
            """
            for error in invalid_record['errors']:
                report += f"""- Field: {error['field']}
                    Error: {error['message']}
                """

    return report