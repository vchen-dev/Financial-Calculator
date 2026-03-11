# Earnings & Expenses Calculator
# MIT License

# Imports
import os
import time
import turtle
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Turtle for optional painting
t = turtle.Turtle()

# Variables
payments = []         # Names of payments
prices = []           # Amounts of payments
y_axis = []           # Income values (actual income)
x_axis = []           # X-axis values for plotting
backup_prices = []    # Backup of prices for removing
answer_question_1 = False
answer_question_2 = False

# Functions
def calculate_slope(x1, y1, x2, y2):
    """Calculate slope between two points"""
    slope = (y2 - y1) / (x2 - x1)
    return round(slope, 2)

def print_menu():
    print("-" * 60)
    print("Welcome to Earnings Calculator Program")
    print("This program calculates your earnings and tracks expenses.")
    print("-" * 60)
    print("Choose an option:")
    print("1) Collect income data (without expenses)")
    print("2) Add expenses and track spending")
    print("3) Plot graph")
    print("4) Optional painting")

# Main program loop
direction = ""
while direction != "3":
    os.system("clear")
    print_menu()
    direction = input("Select your option: ")

    # Option 1: Collect income data
    if direction == "1" and not answer_question_1:
        os.system("clear")
        time_period = input("Time period (day/month/year): ").lower()
        while time_period not in ["day", "month", "year"]:
            print("Invalid input.")
            time_period = input("Time period (day/month/year): ").lower()

        income_unit = input("Income unit (ten/hundred/thousand): ").lower()
        units = {"ten": 10, "hundred": 100, "thousand": 1000}
        while income_unit not in units:
            print("Invalid input.")
            income_unit = input("Income unit (ten/hundred/thousand): ").lower()
        unit_value = units[income_unit]

        max_time = int(input(f"Maximum number of {time_period}s: "))
        answer_question_1 = True

        # Collect income values
        for i in range(max_time):
            income = int(input(f"Earning for {time_period} {i+1}: "))
            income_normalized = income / unit_value
            y_axis.append(income_normalized)
            x_axis.append(i + 1)

    elif direction == "1" and answer_question_1:
        print("You have already completed income data collection.")

    # Option 2: Manage expenses
    elif direction == "2":
        if not answer_question_1:
            print("Complete option 1 first.")
            continue

        option = ""
        while option != "g":
            os.system("clear")
            print("Expense Management Menu:")
            print("a) Add a new expense")
            print("b) Remove an expense")
            print("c) Insert a payment")
            print("d) Swap payments")
            print("e) Most expensive payment")
            print("f) List all payments")
            print("g) Go back")
            option = input("Choose an option: ")

            if option == "a":
                name = input("Payment name: ")
                amount = float(input("Payment amount: "))
                day = int(input(f"What {time_period} was this payment on: "))
                payments.append(f"{name} (${amount}) on {time_period} {day}")
                prices.append(amount)
                backup_prices.append(amount)

            elif option == "b":
                if not payments:
                    print("No payments to remove.")
                    continue
                for idx, p in enumerate(payments, 1):
                    print(f"{idx}. {p}")
                remove_idx = int(input("Remove which expense (number): ")) - 1
                if 0 <= remove_idx < len(payments):
                    payments.pop(remove_idx)
                    prices.pop(remove_idx)
                    backup_prices.pop(remove_idx)
                else:
                    print("Invalid selection.")

            elif option == "f":
                if payments:
                    for idx, p in enumerate(payments, 1):
                        print(f"{idx}. {p}")
                    print(f"Total payments: {sum(prices)}")
                    print(f"Max payment: {max(prices)}")
                    print(f"Average payment: {sum(prices)/len(prices):.2f}")
                    time.sleep(4)
                else:
                    print("No payments recorded.")

            # Additional options (c, d, e) can be implemented similarly

    # Option 3: Plot graph
    elif direction == "3":
        if not answer_question_1:
            print("Complete data collection first.")
            continue
        plt.plot(x_axis, y_axis, color="red", marker="o", label="Income")
        plt.title("Income Graph")
        plt.xlabel(f"Time ({time_period})")
        plt.ylabel(f"Income unit ({income_unit})")
        plt.grid(True)
        plt.legend()
        plt.show()

    # Option 4: Painting
    elif direction == "4":
        paint_option = input("Do you want to see painting? 1)Yes 2)No: ")
        if paint_option == "1":
            colors = ["red", "orange", "yellow", "green", "blue", "indigo", "violet"]
            t.pendown()
            t.pensize(4)
            for i in range(300):
                t.color(colors[i % len(colors)])
                t.width(i / 100 + 1)
                t.forward(i)
                t.left(59)
        else:
            continue

    else:
        print("Invalid selection.")
