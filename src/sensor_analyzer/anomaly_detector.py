
SENSOR_THRESHOLDS = {
    'S01' : {'min' : 0.2, 'max' : 50.0},
    'S02' : {'min' : 0.5, 'max' : 50.0},
    'S03' : { 'min': 0.0, 'max' : 80.0}
}

def detect_anomalies(readings, sensor_thresholds) :
    anomaly_records = []
    for sensor_reading in readings:
        if sensor_reading['sensor_id'] not in sensor_thresholds:
            raise ValueError('No thresholds are defined for sensor {}'.format(sensor_reading['sensor_id']))
        current_thresholds = sensor_thresholds[sensor_reading['sensor_id']]
        minimum = current_thresholds['min']
        maximum = current_thresholds['max']
        value = sensor_reading['value']
        if value > maximum :
            anomaly_records.append({'sensor_id' : sensor_reading['sensor_id'], 'record' : sensor_reading, 'reason' : 'above_maximum', 'limit' : maximum})
        elif value < minimum:
            anomaly_records.append({'sensor_id' : sensor_reading['sensor_id'], 'record' : sensor_reading, 'reason' : 'below_minimum', 'limit' : minimum})

    return anomaly_records

