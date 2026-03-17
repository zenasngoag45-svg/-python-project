# Electrical Engineering Calculator

import math


def ohms_law():
    print("\nOhm's Law Calculator")
    print("1. Find Voltage (V = I * R)")
    print("2. Find Current (I = V / R)")
    print("3. Find Resistance (R = V / I)")

    choice = input("Choose option: ")

    if choice == "1":
        I = float(input("Enter Current (I) in Amps: "))
        R = float(input("Enter Resistance (R) in Ohms: "))
        V = I * R
        print("Voltage =", V, "Volts")

    elif choice == "2":
        V = float(input("Enter Voltage (V) in Volts: "))
        R = float(input("Enter Resistance (R) in Ohms: "))
        I = V / R
        print("Current =", I, "Amps")

    elif choice == "3":
        V = float(input("Enter Voltage (V) in Volts: "))
        I = float(input("Enter Current (I) in Amps: "))
        R = V / I
        print("Resistance =", R, "Ohms")


def power_calculation():
    print("\nPower Calculator (P = V * I)")
    V = float(input("Enter Voltage (V): "))
    I = float(input("Enter Current (I): "))
    P = V * I
    print("Power =", P, "Watts")


def series_resistors():
    print("\nSeries Resistors Calculator")
    n = int(input("How many resistors? "))
    total = 0

    for i in range(n):
        r = float(input(f"Enter resistor {i + 1} value (Ohms): "))
        total += r

    print("Total Resistance =", total, "Ohms")


def parallel_resistors():
    print("\nParallel Resistors Calculator")
    n = int(input("How many resistors? "))
    total = 0

    for i in range(n):
        r = float(input(f"Enter resistor {i + 1} value (Ohms): "))
        total += 1 / r

    result = 1 / total
    print("Total Resistance =", result, "Ohms")


while True:
    print("\n--- Electrical Engineering Calculator ---")
    print("1. Ohm's Law")
    print("2. Electrical Power")
    print("3. Series Resistors")
    print("4. Parallel Resistors")
    print("5. Exit")

    option = input("Select option: ")

    if option == "1":
        ohms_law()
    elif option == "2":
        power_calculation()
    elif option == "3":
        series_resistors()
    elif option == "4":
        parallel_resistors()
    elif option == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid choice")
