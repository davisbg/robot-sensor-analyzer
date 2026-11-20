import unittest
from sensor_analyzer.validator import validate_required_fields, validate_timestamp, validate_sensor_configuration, validate_sensor_value

class TestValidateRequiredFields(unittest.TestCase) :

    def test_all_fields_valid(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
        'sensor_id': 'S01',
        'sensor_type': 'lidar',
        'value': '2.45',
        'unit': 'm'}
        is_valid, errors = validate_required_fields(record)
        self.assertTrue(is_valid)
        self.assertEqual([], errors)

    def test_missing_field(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
                'sensor_id': 'S01',
                'sensor_type': 'lidar',
                'unit': 'm'}
        is_valid, errors = validate_required_fields(record)
        self.assertFalse(is_valid)
        self.assertIn({'type': 'missing_field','field': 'value','message': 'The reading is missing field: value'}, errors)

    def test_empty_field(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
        'sensor_id': '',
        'sensor_type': 'lidar',
        'value': '2.45',
        'unit': 'm'}
        is_valid, errors = validate_required_fields(record)
        self.assertFalse(is_valid)
        self.assertIn({'type': 'empty/whitespace_value','field': 'sensor_id','message': 'The reading has no value at sensor_id field'}, errors)

    def test_whitespace_field(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
        'sensor_id': 'S01',
        'sensor_type': 'lidar',
        'value': '2.45',
        'unit': '           '}
        is_valid, errors = validate_required_fields(record)
        self.assertFalse(is_valid)
        self.assertIn({'type': 'empty/whitespace_value','field': 'unit','message': 'The reading has no value at unit field'}, errors)

    def test_unexpected_field(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
        'sensor_id': 'S01',
        'sensor_type': 'lidar',
        'application': 'ground',
        'value': '2.45',
        'unit': 'm'}
        is_valid, errors = validate_required_fields(record)
        self.assertFalse(is_valid)
        self.assertIn({'type': 'unexpected_field','field': 'application','message': 'The reading contains an unexpected field: application'}, errors)

    def test_multiple_errors(self) :
        record = {'timestamp': '2026-11-09T10:00:00',
        'sensor_id': '',
        'sensor_type': 'lidar',
        'application': 'ground',
        'value': '2.45'}
        is_valid, errors = validate_required_fields(record)
        self.assertFalse(is_valid)
        self.assertIn({'type': 'unexpected_field','field': 'application','message': 'The reading contains an unexpected field: application'}, errors)
        self.assertIn({'type': 'missing_field','field': 'unit','message': 'The reading is missing field: unit'}, errors)
        self.assertIn({'type': 'empty/whitespace_value','field': 'sensor_id','message': 'The reading has no value at sensor_id field'}, errors)



class TestValidateTimestamp(unittest.TestCase) :

    def test_valid_timestamp(self) :
        timestamp = '2026-11-09T10:00:00'
        is_valid, errors = validate_timestamp(timestamp)
        self.assertTrue(is_valid)
        self.assertEqual([], errors)

    def test_invalid_timestamp(self):
        timestamp = 'not-a-date'
        is_valid, errors = validate_timestamp(timestamp)

        self.assertFalse(is_valid)
        self.assertEqual('invalid_timestamp', errors[0]['type'])
        self.assertEqual('timestamp', errors[0]['field'])
        self.assertTrue(errors[0]['message'])


    def test_invalid_month(self):
        timestamp = '2026-13-09T10:00:00'
        is_valid, errors = validate_timestamp(timestamp)

        self.assertFalse(is_valid)
        self.assertEqual('invalid_timestamp', errors[0]['type'])
        self.assertEqual('timestamp', errors[0]['field'])
        self.assertTrue(errors[0]['message'])


    def test_invalid_day(self):
        timestamp = '2026-11-32T10:00:00'
        is_valid, errors = validate_timestamp(timestamp)
    
        self.assertFalse(is_valid)
        self.assertEqual('invalid_timestamp', errors[0]['type'])
        self.assertEqual('timestamp', errors[0]['field'])
        self.assertTrue(errors[0]['message'])

class TestValidateSensorConfiguration(unittest.TestCase) :

    def test_valid_configuration(self) :
        record = {'timestamp': '2026-11-09T10:00:00', 'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': '25.5', 'unit': 'C'}
        is_valid, errors = validate_sensor_configuration(record)
        self.assertTrue(is_valid)
        self.assertEqual(errors, [])

    def test_unknown_sensor_id(self) :
        record = {'timestamp': '2026-11-09T10:00:00', 'sensor_id': 'S24', 'sensor_type': 'temperature', 'value': '25.5', 'unit': 'C'}
        is_valid, errors = validate_sensor_configuration(record)
        self.assertFalse(is_valid)
        self.assertIn({'type' : 'invalid_sensor_configuration', 'field' : 'sensor_id', 'message' : 'The sensor ID is not valid'}, errors)

    def test_incorrect_sensor_type(self) :
        record = {'timestamp': '2026-11-09T10:00:00', 'sensor_id': 'S01', 'sensor_type': 'humidity', 'value': '25.5', 'unit': 'C'}
        is_valid, errors = validate_sensor_configuration(record)
        self.assertFalse(is_valid) 
        self.assertIn({'type' : 'invalid_sensor_configuration', 'field' : 'sensor_type', 'message' : 'The sensor type is not valid'}, errors)

    def test_incorrect_unit(self) :
        record = {'timestamp': '2026-11-09T10:00:00', 'sensor_id': 'S01', 'sensor_type': 'temperature', 'value': '25.5', 'unit': 'wr'}
        is_valid, errors = validate_sensor_configuration(record)
        self.assertFalse(is_valid)
        self.assertIn({'type' : 'invalid_sensor_configuration', 'field' : 'unit', 'message' : 'The sensor unit is not valid'}, errors)

    def test_incorrect_type_and_unit(self) :
        record = {'timestamp': '2026-11-09T10:00:00', 'sensor_id': 'S01', 'sensor_type': 'pressure', 'value': '25.5', 'unit': 'psi'}
        is_valid, errors = validate_sensor_configuration(record)
        self.assertFalse(is_valid)
        self.assertIn({'type' : 'invalid_sensor_configuration', 'field' : 'unit', 'message' : 'The sensor unit is not valid'}, errors)
        self.assertIn({'type' : 'invalid_sensor_configuration', 'field' : 'sensor_type', 'message' : 'The sensor type is not valid'}, errors)


class TestValidateSensorValue(unittest.TestCase) :

    def test_valid_integer(self) :
        value = '25'
        is_valid, errors = validate_sensor_value(value)
        self.assertTrue(is_valid) 
        self.assertEqual(errors, [])

    def test_valid_decimal(self) :
        value = '2.45'
        is_valid, errors = validate_sensor_value(value)
        self.assertTrue(is_valid) 
        self.assertEqual(errors, [])

    def test_valid_negative(self) :
        value = '-3.2'                                 
        is_valid, errors = validate_sensor_value(value)
        self.assertTrue(is_valid)                      
        self.assertEqual(errors, [])              

    def test_nonnumeric(self) :
        value = 'abc'                                 
        is_valid, errors = validate_sensor_value(value)  
        self.assertFalse(is_valid)
        self.assertEqual(errors[0]['type'], 'invalid_value')
        self.assertEqual(errors[0]['field'], 'value')
        self.assertTrue(errors[0]['message']) 

    def test_empty_string(self) :
        value = ''                                 
        is_valid, errors = validate_sensor_value(value)  
        self.assertFalse(is_valid)
        self.assertEqual(errors[0]['type'], 'invalid_value')
        self.assertEqual(errors[0]['field'], 'value')
        self.assertTrue(errors[0]['message']) 

    def test_none(self) :
        value = None                                 
        is_valid, errors = validate_sensor_value(value)  
        self.assertFalse(is_valid)
        self.assertEqual(errors[0]['type'], 'invalid_value')
        self.assertEqual(errors[0]['field'], 'value')
        self.assertTrue(errors[0]['message']) 

    def test_nan(self) :
        value = 'nan'                                 
        is_valid, errors = validate_sensor_value(value)  
        self.assertFalse(is_valid)
        self.assertIn({'type' : 'invalid_value', 'field' : 'value', 'message' : 'The value of the measurement is not finite'}, errors)

    def test_positive_inf(self) :
        value = 'inf'
        is_valid, errors = validate_sensor_value(value)
        self.assertFalse(is_valid) 
        self.assertIn({'type' : 'invalid_value', 'field' : 'value', 'message' : 'The value of the measurement is not finite'}, errors)

    def test_negative_inf(self) :
        value = '-inf'
        is_valid, errors = validate_sensor_value(value)
        self.assertFalse(is_valid) 
        self.assertIn({'type' : 'invalid_value', 'field' : 'value', 'message' : 'The value of the measurement is not finite'}, errors)




if __name__ == "__main__":
    unittest.main()