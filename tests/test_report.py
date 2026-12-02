import unittest
from sensor_analyzer.report import generate_text_report


class TestGenerateTextReport(unittest.TestCase):

    def test_generate_text_report(self):
        valid_records = [
            {'sensor_id': 'S01', 'value': 2.5},
            {'sensor_id': 'S01', 'value': 3.0},
            {'sensor_id': 'S02', 'value': 1.2}
        ]

        invalid_records = [
            {'sensor_id': 'S01', 'record': {'value': 'bad'}, 'errors': []}
        ]

        sensor_statistics = {}

        anomaly_records = [
            {
                'sensor_id': 'S02',
                'record': {
                    'sensor_id': 'S02',
                    'sensor_type': 'ultrasonic',
                    'value': 55.0,
                    'unit': 'm'
                },
                'reason': 'above_maximum',
                'limit': 50.0
            }
        ]

        report = generate_text_report(
            valid_records,
            invalid_records,
            sensor_statistics,
            anomaly_records
        )

        self.assertIn('Total records:       4', report)
        self.assertIn('Valid records:       3', report)
        self.assertIn('Invalid records:     1', report)
        self.assertIn('Detected anomalies:  1', report)

    def test_sensor_statistics_in_report(self):
        valid_records = []
        invalid_records = []

        sensor_statistics = {
            'S01': {
                'sensor_type': 'lidar',
                'unit': 'm',
                'count': 10,
                'mean': 12.5,
                'min': 2.45,
                'max': 35.2
            }
        }

        anomaly_records = []

        report = generate_text_report(
            valid_records,
            invalid_records,
            sensor_statistics,
            anomaly_records
        )

        self.assertIn('SENSOR STATISTICS', report)
        self.assertIn('Sensor: S01 (lidar)', report)
        self.assertIn('Measurements: 10', report)
        self.assertIn('Mean: 12.50 m', report)
        self.assertIn('Minimum: 2.45 m', report)
        self.assertIn('Maximum: 35.20 m', report)

    def test_anomaly_details_in_report(self):
        valid_records = []
        invalid_records = []
        sensor_statistics = {}

        anomaly_records = [
            {
                'sensor_id': 'S02',
                'record': {
                    'sensor_id': 'S02',
                    'sensor_type': 'ultrasonic',
                    'value': 55.0,
                    'unit': 'm'
                },
                'reason': 'above_maximum',
                'limit': 50.0
            }
        ]

        report = generate_text_report(
            valid_records,
            invalid_records,
            sensor_statistics,
            anomaly_records
        )

        self.assertIn('ANOMALY DETAILS', report)
        self.assertIn('Sensor: S02 (ultrasonic)', report)
        self.assertIn('Reading: 55.00 m', report)
        self.assertIn('Above maximum threshold', report)
        self.assertIn('Threshold: 50.00 m', report)


    def test_validation_errors_in_report(self) :
        valid_records = []

        invalid_records = [
            {
                'sensor_id': 'S01',
                'record': {
                    'timestamp': 'invalid timestamp',
                    'sensor_id': 'S01',
                    'sensor_type': 'lidar',
                    'value': 'bad',
                    'unit': 'm'
                },
                'errors': [
                    {
                        'type': 'invalid_timestamp',
                        'field': 'timestamp',
                        'message': 'Timestamp must be a valid ISO format'
                    },
                    {
                        'type': 'invalid_value',
                        'field': 'value',
                        'message': 'Measurement must be numeric'
                    }
                ]
            }
        ]
    
        sensor_statistics = {}
        anomaly_records = []
    
        report = generate_text_report(
            valid_records,
            invalid_records,
            sensor_statistics,
            anomaly_records
        )
    
        self.assertIn('VALIDATION ERRORS', report)
        self.assertIn('Invalid Record 1', report)
        self.assertIn('Sensor ID: S01', report)
        self.assertIn('Field: timestamp', report)
        self.assertIn('Timestamp must be a valid ISO format', report)
        self.assertIn('Field: value', report)
        self.assertIn('Measurement must be numeric', report)


if __name__ == "__main__":
    unittest.main()