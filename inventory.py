import csv


def add_chemical(
    chemical_name,
    stock,
    unit,
    price_per_unit,
    monthly_consumption,
    expiry_days
):

    with open("chemical_data.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            chemical_name,
            stock,
            unit,
            price_per_unit,
            monthly_consumption,
            expiry_days
        ])


def get_inventory():

    with open("chemical_data.csv", "r") as file:

        reader = csv.reader(file)

        return list(reader)