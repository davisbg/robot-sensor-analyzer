import statistics

def group_readings_by_sensor(readings) :
    organized_readings = {}

    for reading in readings:
        organized_readings.setdefault(reading['sensor_id'], []).append(reading)

    return organized_readings


def calculate_sensor_statistics(grouped_readings) :
    sensor_statistics = {}
    for sensor_id, readings in grouped_readings.items():
        if len(readings) == 0:
            raise ValueError('Sensor group cannot be empty')
        measurement_values = [reading['value'] for reading in readings]
        sensor_statistics[sensor_id] = {
            'sensor_type' : readings[0]['sensor_type'],
            'unit' : readings[0]['unit'],
            'count' : len(readings),
            'mean' : statistics.mean(measurement_values),
            'min' : min(measurement_values),
            'max' : max(measurement_values)
        }

    return sensor_statistics