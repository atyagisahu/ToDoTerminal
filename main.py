import matplotlib.pyplot as plt

from datetime import datetime

import os

import csv

fn = os.path.join(os.path.dirname(__file__), "tdl.csv")

tdl = []

def w2f():
    with open(fn, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=[
            "name", "status", "date", "findate"
            ])
        writer.writeheader()
        writer.writerows(tdl)

def lff():
    if os.path.exists(fn):
        with open(fn, "r") as file:
            reader = csv.DictReader(file)

            for td in reader:
                tdl.append(td)

lff()

def addtd():
    name = input("Enter todo name: ")

    if name.strip() == "":
        print("Todo name cannot be empty.")
        return

    td = {
        "name": name,
        "status": "Pending",
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    tdl.append(td)
    w2f()
    print("Todo added.")

def peek():
    if not tdl:
        print("No todos available.")
        return

    print("\nYOUR TODOS:")

    for i, td in enumerate(tdl, 1):
        print(f"{i}. {td['name']} | {td['status']} | {td['date']}")

def fintd():
    if not tdl:
        print("No todos available.")
        return

    peek()

    try:
        number = int(input("Enter todo number: "))

        if 1 <= number <= len(tdl):
            tdl[number - 1]["status"] = "Completed"
            tdl[number - 1]["findate"] = datetime.now().strftime("%Y-%m-%d")
            w2f()
            print("Todo completed successfully!")
        else:
            print("Invalid todo number.")

    except ValueError:
        print("Please enter a valid number.")


def rmtd():
    if not tdl:
        print("No todos available.")
        return

    peek()

    try:
        number = int(input("Enter todo number: "))

        if 1 <= number <= len(tdl):
            tdl.pop(number - 1)
            w2f()
            print("Todo deleted.")
        else:
            print("Invalid todo number.")

    except ValueError:
        print("Please enter a valid number.")

def report():
    total = len(tdl)
    completed = 0

    for td in tdl:
        if td["status"] == "Completed":
            completed += 1

    pending = total - completed

    if total > 0:
        percentage = (completed / total) * 100
    else:
        percentage = 0

    print("\nPRODUCTIVITY REPORT: ")
    print("Total Todos:", total)
    print("Completed Todos:", completed)
    print("Pending Todos:", pending)
    print(f"Completion Rate: {percentage:.2f}%")

def charttd():
    if not tdl:
        print("No todos available.")
        return

    completed = 0
    daily = {}

    for td in tdl:
        if td["status"] == "Completed":
            completed += 1

            date = td.get("findate") or td["date"]
            daily[date] = daily.get(date, 0) + 1

    pending = len(tdl) - completed

    plt.figure(figsize=(8, 6))
    plt.pie(
        [completed, pending],
        labels=["Finished", "Pending"],
        autopct="%1.1f%%",
        colors=["blue", "red"]
    )
    plt.title("Todo Completion Status")
    plt.show()

    if daily:
        dates = sorted(daily)
        counts = [daily[date] for date in dates]

        plt.figure(figsize=(7, 5))
        plt.bar(dates, counts, color="purple")
        plt.xlabel("Date")
        plt.ylabel("Completed Todos")
        plt.title("Daily Productivity Trend")
        plt.tight_layout()
        plt.show()

print("Welcome to ToDoTerminal!")
while True:
    print("\n1 - View Todo")
    print("2 - Complete Todo")
    print("3 - Add Todos")
    print("4 - Delete Todo")
    print("5 - Show Charts")
    print("6 - Productivity Report")
    print("7 - Exit")
    received = input("\nInput: ")
    if received == "1":
        peek()
    elif received == "2":
        fintd()
    elif received == "3":
        addtd()
    elif received == "4":
        rmtd()
    elif received == "5":
        charttd()
    elif received == "6":
        report()
    elif received == "7":
        print("We hope you found ToDoTerminal useful!")
        break
    else:
        print("Invalid. Please Provide Input Again.")