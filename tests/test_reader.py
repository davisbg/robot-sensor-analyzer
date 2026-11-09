import unittest
import tempfile
from sensor_analyzer.reader import read_sensor_data
from pathlib import Path

class TestReadSensorData(unittest.TestCase) :


    def test_read_valid_csv(self) :
        project_root = Path(__file__).resolve().parents[1]
        path = project_root/'data'/'sample_readings.csv'
        readings = read_sensor_data(path)

        self.assertEqual(30, len(readings))
        self.assertEqual('S01', readings[0]['sensor_id'])


    def test_none_file_path(self) :
        with self.assertRaises(ValueError):
            read_sensor_data(None)

    def test_empty_file_path(self) :
        with self.assertRaises(ValueError) :
            read_sensor_data('')

    def test_file_not_found(self):
        project_root = Path(__file__).resolve().parents[1]
        path = project_root / 'data' / 'nonexistent.csv'
        with self.assertRaises(FileNotFoundError) :
            read_sensor_data(path)

    def test_empty_csv_file(self) :
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / 'empty.csv'
            path.touch()

            with self.assertRaises(ValueError) :
                read_sensor_data(path)


    def test_only_header_file(self) :
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / 'empty.csv'
            path.write_text('timestamp,sensor_id,sensor_type,value,unit\n', encoding='utf-8')

            self.assertEqual(read_sensor_data(path), [])

if __name__ == "__main__":
    unittest.main()