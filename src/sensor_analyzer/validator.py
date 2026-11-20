from datetime import datetime
from math import isfinite
REQUIRED_FIELDS = ('timestamp', 'sensor_id', 'sensor_type', 'value', 'unit')
ERROR_TYPES = ('missing_field', 'unexpected_field', 'invalid_value', 'invalid_timestamp', 'invalid_sensor_configuration', 'empty/whitespace_value')
sensor_config = {'S01': {'type': 'lidar', 'unit': 'm'}, 'S02': {'type': 'ultrasonic', 'unit': 'm'}, 'S03': {'type': 'temperature', 'unit': 'C'}}

def validate_required_fields(record) :

    found_errors = []
    for item in REQUIRED_FIELDS:
        if item not in record:
            found_errors.append({'type': 'missing_field', 'field' : item, 'message' : 'The reading is missing field: {}'.format(item)})
    for key, value in record.items():
        if key not in REQUIRED_FIELDS:
            found_errors.append({'type': 'unexpected_field', 'field' : key, 'message' : 'The reading contains an unexpected field: {}'.format(key)})
            continue
        if (value is None) or (value.strip() == ""):
            found_errors.append({'type': 'empty/whitespace_value', 'field' : key, 'message' : 'The reading has no value at {} field'.format(key)})

    return len(found_errors) == 0, found_errors


def validate_timestamp(timestamp) :
    found_errors = []
    try:
        datetime.fromisoformat(timestamp)
    except ValueError as error:
        found_errors.append({'type': 'invalid_timestamp', 'field' : 'timestamp', 'message' : str(error)})
    
    return len(found_errors) == 0, found_errors

def validate_sensor_configuration(record) :
    found_errors = []
    sensor_id = record['sensor_id']
    if sensor_id not in sensor_config:
        found_errors.append({'type' : 'invalid_sensor_configuration', 'field' : 'sensor_id', 'message' : 'The sensor ID is not valid'})
        return len(found_errors) == 0, found_errors
    expected_config = sensor_config[sensor_id]
    if record['sensor_type'] != expected_config['type']:
        found_errors.append({'type' : 'invalid_sensor_configuration', 'field' : 'sensor_type', 'message' : 'The sensor type is not valid'})
    if record['unit'] != expected_config['unit'] :
        found_errors.append({'type' : 'invalid_sensor_configuration', 'field' : 'unit', 'message' : 'The sensor unit is not valid'})
    return len(found_errors) == 0, found_errors


def validate_sensor_value(value) :
    found_errors = []
    try:
        numerical_value = float(value)
    except (ValueError, TypeError) as error:
        found_errors.append({'type' : 'invalid_value', 'field' : 'value', 'message' : str(error)})
        return len(found_errors) == 0, found_errors

    if not isfinite(numerical_value) :
        found_errors.append({'type' : 'invalid_value', 'field' : 'value', 'message' : 'The value of the measurement is not finite'})

    return len(found_errors) == 0, found_errors


def validate_sensor_data(readings) :
    valid_records = []
    invalid_records = []
    for reading in readings:
        is_valid, errors = validate_required_fields(reading)
        
