import json
import sys

def build_values_map(values_json):
    return {item["id"]: item["value"] for item in values_json["values"]}


def fill_values(test_node, values_map):
    test_id = test_node.get("id")
    if test_id in values_map:
        test_node["value"] = values_map[test_id]

    if "values" in test_node:
        for child in test_node["values"]:
            fill_values(child, values_map)


def main(values_path, tests_path, report_path):
    with open(values_path, "r", encoding="utf-8") as f:
        values_json = json.load(f)

    with open(tests_path, "r", encoding="utf-8") as f:
        tests_json = json.load(f)

    values_map = build_values_map(values_json)

    for t in tests_json["tests"]:
        fill_values(t, values_map)

    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(tests_json, f, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(1)

    main(sys.argv[1], sys.argv[2], sys.argv[3])
