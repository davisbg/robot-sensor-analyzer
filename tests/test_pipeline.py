import unittest
from sensor_analyzer.pipeline import run_pipeline



class TestPipeline(unittest.TestCase) :

    def test_pipeline_generates_report(self) :
        report = run_pipeline('data/sample_readings.csv')

        self.assertIsInstance(report, str)
        self.assertIn('Total records:       30', report)
        self.assertIn('Valid records:       30', report)
        self.assertIn('Sensor: S01 (lidar)', report)
        self.assertIn('Sensor: S02 (ultrasonic)', report)
        self.assertIn('Sensor: S03 (temperature)', report)


if __name__ == "__main__":
    unittest.main()
    