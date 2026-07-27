import pandas as pd


def clean_records(records):

    cleaned = []

    for item in records:

        row = {}

        row["name"] = item.get("name", "Unknown")

        for column in item.get("column_values", []):

            key = column.get("id")

            value = column.get("text")

            if value is None or value == "":
                value = "Unknown"

            row[key] = value.strip()

        cleaned.append(row)


    return cleaned