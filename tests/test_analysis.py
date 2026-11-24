import unittest
import copy
from sensor_analyzer.analysis import group_readings_by_sensor, calculate_sensor_statistics

class TestGroupReadingsBySensor(unittest.TestCase) :

    def test_single_reading(self):
        readings = [{'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.45, 'unit': 'm'}]
        organized_readings = group_readings_by_sensor(readings)
        self.assertEqual(len(organized_readings), 1)
        self.assertIn('S01', organized_readings)
        self.assertEqual(len(organized_readings['S01']), 1)

    def test_empty_input(self) :
        readings = []
        organized_readings = group_readings_by_sensor(readings)
        self.assertEqual(organized_readings, {})
        self.assertEqual(len(organized_readings), 0)

    def test_multiple_sensors(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.45, 'unit': 'm'},
            {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 1.25, 'unit': 'm'},
            {'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': 25.5, 'unit': 'C'}
        ]
        organized_readings = group_readings_by_sensor(readings)
        self.assertIn('S01', organized_readings)
        self.assertIn('S02', organized_readings)
        self.assertIn('S03', organized_readings)
        self.assertEqual(len(organized_readings), 3)
        self.assertEqual(len(organized_readings['S01']), 1)
        self.assertEqual(len(organized_readings['S02']), 1)
        self.assertEqual(len(organized_readings['S03']), 1)

    def test_repeated_sensor_ids(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.45, 'unit': 'm'},
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 3.10, 'unit': 'm'}
        ]
        organized_readings = group_readings_by_sensor(readings)
        self.assertIn('S01', organized_readings)
        self.assertEqual(len(organized_readings), 1)
        self.assertEqual(len(organized_readings['S01']), 2)

    def test_original_records_unchanged(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.45, 'unit': 'm'},
            {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 1.25, 'unit': 'm'},
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 3.10, 'unit': 'm'},
            {'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': 25.5, 'unit': 'C'}
        ]
        copy_readings = copy.deepcopy(readings)
        organized_readings = group_readings_by_sensor(readings)
        self.assertEqual(readings, copy_readings)



class TestCalculateSensorStatistics(unittest.TestCase) :

    def test_single_sensor_statistics(self) :
        grouped_readings = {
            'S01': [
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.0, 'unit': 'm'},
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 4.0, 'unit': 'm'},
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 6.0, 'unit': 'm'}
            ]
        }
        sensor_statistics = calculate_sensor_statistics(grouped_readings)
        self.assertIn('S01', sensor_statistics)
        self.assertEqual(len(sensor_statistics), 1)
        self.assertEqual(sensor_statistics['S01']['sensor_type'], 'lidar')
        self.assertEqual(sensor_statistics['S01']['unit'], 'm')
        self.assertEqual(sensor_statistics['S01']['count'], 3)
        self.assertEqual(sensor_statistics['S01']['mean'], 4.0)
        self.assertEqual(sensor_statistics['S01']['min'], 2.0)
        self.assertEqual(sensor_statistics['S01']['max'], 6.0)

    def test_multiple_sensor_statistics(self):
        grouped_readings = {
            'S01': [
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 2.0, 'unit': 'm'},
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 4.0, 'unit': 'm'},
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 6.0, 'unit': 'm'}
            ],
            'S02': [
                {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 10.0, 'unit': 'm'},
                {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 20.0, 'unit': 'm'}
            ],
            'S03': [
                {'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': 20.0, 'unit': 'C'},
                {'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': 30.0, 'unit': 'C'}
            ]
        }
        sensor_statistics = calculate_sensor_statistics(grouped_readings)
        self.assertIn('S01', sensor_statistics)
        self.assertIn('S02', sensor_statistics)
        self.assertIn('S03', sensor_statistics)
        self.assertEqual(len(sensor_statistics), 3)
        self.assertEqual(sensor_statistics['S01']['sensor_type'], 'lidar')
        self.assertEqual(sensor_statistics['S02']['sensor_type'], 'ultrasonic')
        self.assertEqual(sensor_statistics['S03']['sensor_type'], 'temperature')
        self.assertEqual(sensor_statistics['S01']['unit'], 'm')
        self.assertEqual(sensor_statistics['S02']['unit'], 'm')
        self.assertEqual(sensor_statistics['S03']['unit'], 'C')
        self.assertEqual(sensor_statistics['S01']['count'], 3)
        self.assertEqual(sensor_statistics['S02']['count'], 2)
        self.assertEqual(sensor_statistics['S03']['count'], 2)
        self.assertEqual(sensor_statistics['S01']['mean'], 4.0)
        self.assertEqual(sensor_statistics['S02']['mean'], 15.0)
        self.assertEqual(sensor_statistics['S03']['mean'], 25.0)
        self.assertEqual(sensor_statistics['S01']['min'], 2.0)
        self.assertEqual(sensor_statistics['S02']['min'], 10.0)
        self.assertEqual(sensor_statistics['S03']['min'], 20.0)
        self.assertEqual(sensor_statistics['S01']['max'], 6.0)
        self.assertEqual(sensor_statistics['S02']['max'], 20.0)
        self.assertEqual(sensor_statistics['S03']['max'], 30.0)

    def test_empty_input(self) :
        grouped_readings = {}
        sensor_statistics = calculate_sensor_statistics(grouped_readings)
        self.assertEqual(sensor_statistics, {})
        self.assertEqual(len(sensor_statistics), 0)

    def test_single_reading(self) :
        grouped_readings = {
            'S01': [
                {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 5.5, 'unit': 'm'}
            ]
        }
        sensor_statistics = calculate_sensor_statistics(grouped_readings)
        self.assertIn('S01', sensor_statistics)
        self.assertEqual(len(sensor_statistics), 1)
        self.assertEqual(sensor_statistics['S01']['sensor_type'], 'lidar')
        self.assertEqual(sensor_statistics['S01']['unit'], 'm')
        self.assertEqual(sensor_statistics['S01']['count'], 1)
        self.assertEqual(sensor_statistics['S01']['mean'], 5.5)
        self.assertEqual(sensor_statistics['S01']['min'], 5.5)
        self.assertEqual(sensor_statistics['S01']['max'], 5.5)

    def test_empty_sensor_group(self) :
        grouped_readings = {
            'S01': []
        }
        with self.assertRaises(ValueError) :
            calculate_sensor_statistics(grouped_readings)






if __name__ == '__main__':
    unittest.main()

