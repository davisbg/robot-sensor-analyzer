import unittest
import copy
from sensor_analyzer.anomaly_detector import detect_anomalies


class TestDetectAnomalies(unittest.TestCase) :

    SENSOR_THRESHOLDS = {
        'S01' : {'min' : 0.2, 'max' : 50.0},
        'S02' : {'min' : 0.5, 'max' : 50.0},
        'S03' : { 'min': 0.0, 'max' : 80.0}
    }

    def test_above_maximum(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 55.0, 'unit': 'm'}
        ]
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies), 1)
        self.assertEqual(anomalies[0]['sensor_id'], 'S01')
        self.assertEqual(anomalies[0]['reason'], 'above_maximum')
        self.assertEqual(anomalies[0]['limit'], 50.0)

    def test_below_minimum(self): 
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 0.1, 'unit': 'm'}
        ]
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies) , 1)
        self.assertEqual(anomalies[0]['sensor_id'], 'S01')
        self.assertEqual(anomalies[0]['reason'], 'below_minimum')
        self.assertEqual(anomalies[0]['limit'], 0.2)

    def test_at_minimum(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 0.2, 'unit': 'm'}
        ]
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies) , 0)                                    

    def test_at_maximum(self) :
        readings = [                                                               
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 50.0, 'unit': 'm'}
        ]                                                                          
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)             
        self.assertEqual(len(anomalies) , 0)                                       

    def test_within_range(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 25.0, 'unit': 'm'}
        ]
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies), 0)                 

    def test_multiple_anomalies(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 0.1, 'unit': 'm'},
            {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 55.0, 'unit': 'm'},
            {'sensor_id': 'S03', 'sensor_type': 'temperature', 'value': 85.0, 'unit': 'C'}
        ]
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies), 3)
        self.assertEqual(anomalies[0]['reason'], 'below_minimum')
        self.assertEqual(anomalies[1]['reason'], 'above_maximum')
        self.assertEqual(anomalies[2]['reason'], 'above_maximum')
        self.assertEqual(anomalies[0]['sensor_id'], 'S01')
        self.assertEqual(anomalies[1]['sensor_id'], 'S02')
        self.assertEqual(anomalies[2]['sensor_id'], 'S03')

    def test_empty_input(self) :
        readings = []
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies), 0)

    def test_missing_thresholds(self) :
        readings = [
            {'sensor_id': 'S04', 'sensor_type': 'lidar', 'value': 5.0, 'unit': 'm'}
        ]
        
        with self.assertRaises(ValueError) :
            detect_anomalies(readings, self.SENSOR_THRESHOLDS)

    def test_original_records_unchanged(self) :
        readings = [
            {'sensor_id': 'S01', 'sensor_type': 'lidar', 'value': 0.1, 'unit': 'm'},
            {'sensor_id': 'S02', 'sensor_type': 'ultrasonic', 'value': 2.0, 'unit': 'm'}
        ]
        original_readings = copy.deepcopy(readings)
        anomalies = detect_anomalies(readings, self.SENSOR_THRESHOLDS)
        self.assertEqual(len(anomalies), 1)  
        self.assertEqual(readings, original_readings)



















if __name__ == "__main__" :
    unittest.main()