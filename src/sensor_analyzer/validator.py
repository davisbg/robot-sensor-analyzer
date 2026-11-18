from datetime import datetime
REQUIRED_FIELDS = ('timestamp', 'sensor_id', 'sensor_type', 'value', 'unit')
ERROR_TYPES = ('missing_field', 'unexpected_field', 'invalid_value', 'invalid_timestamp', 'invalid_sensor_configuration', 'empty/whitespace_value')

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

