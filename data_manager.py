import pandas as pd
from datetime import datetime

FILE = "bmi_data.csv"
# data_manager.py

import csv
from datetime import datetime

FILE_NAME = "bmi_data.csv"


def save_record(name, weight, height, bmi, category):
    """Save a BMI record into CSV file"""
    with open(FILE_NAME, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            name,
            weight,
            height,
            bmi,
            category,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ])


def read_all_records():
    """Read all BMI records from CSV file"""
    records = []
    with open(FILE_NAME, mode="r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            records.append(row)
    return records

def save_data(name, weight, height, bmi, category):
    data = {
        "Name": name,
        "Weight": weight,
        "Height": height,
        "BMI": bmi,
        "Category": category,
        "Date": datetime.now()
    }
    df = pd.DataFrame([data])

    try:
        df.to_csv(FILE, mode='a', header=False, index=False)
    except FileNotFoundError:
        df.to_csv(FILE, index=False)

def load_data(name):
    try:
        df = pd.read_csv(FILE)
        return df[df["Name"] == name]
    except FileNotFoundError:
        return None
