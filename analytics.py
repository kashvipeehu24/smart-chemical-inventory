import csv
import numpy as np


def get_total_chemicals():

    with open("chemical_data.csv", "r") as file:

        reader = csv.reader(file)

        data = list(reader)

    return len(data) - 1

def get_average_stock():

    with open("chemical_data.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        stock = []

        for row in reader:

            stock.append(float(row[1]))

    stock = np.array(stock)

    return np.mean(stock)

def get_total_inventory_value():

    with open("chemical_data.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        stock = []
        price = []

        for row in reader:

            stock.append(float(row[1]))
            price.append(float(row[3]))

    stock = np.array(stock)
    price = np.array(price)

    inventory_value = np.sum(stock * price)

    return inventory_value

def get_low_stock_chemicals():

    with open("chemical_data.csv", "r") as file:

        reader = csv.reader(file)

        next(reader)

        chemicals = []
        stock = []

        for row in reader:

            chemicals.append(row[0])
            stock.append(float(row[1]))

    chemicals = np.array(chemicals)
    stock = np.array(stock)

    low_stock = chemicals[stock < 20]

    return low_stock