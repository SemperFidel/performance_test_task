import json
import sys

def fill_test_values(data, values):
    if isinstance(data, dict):
        if 'id' in data and data['id'] in values:
            data['value'] = values[data['id']]
        return {k: fill_test_values(v, values) for k, v in data.items()}
    elif isinstance(data, list):
        return [fill_test_values(item, values) for item in data]
    else:
        return data

def main():
    if len(sys.argv) != 4:
        raise Exception("Incorrect number of arguments")

    values, tests, report = sys.argv[1:4]

    try:
        with open(values, 'r') as f:
            values_data = json.load(f)

        with open(tests, 'r') as f:
            tests_data = json.load(f)

        values = {item['id']: item['value'] for item in values_data['values']}

        report_data = fill_test_values(tests_data, values)

        with open(report, 'w') as f:
            json.dump(report_data, f, indent=1)

    except (json.JSONDecodeError, UnicodeDecodeError):
        raise Exception("Invalid format of arguments")

if __name__ == "__main__":
    main()