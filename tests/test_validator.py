import unittest
from sensor_analyzer.validator import validate_required_fields, validate_timestamp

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










if __name__ == "__main__":
    unittest.main()