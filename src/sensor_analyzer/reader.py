import csv


def read_sensor_data(file_path) :
    if not file_path:
        raise ValueError('File path cannot be empty')
    sensor_data = []
    with open(file_path, 'r', newline = '', encoding='utf-8') as csv_file:
        readings = csv.DictReader(csv_file)
        if readings.fieldnames is None:
            raise ValueError('File is empty')
        for reading in readings:
            sensor_data.append(reading)    
    return sensor_data




