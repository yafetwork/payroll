"""
Program: payroll.py
Chapter 4 example
2/27/26

Payroll-type application that reads employee data from a text file and calculates then outputs payroll info in tabular format.
"""

import os
import time

# Get the directory where this script is located
fileDir = os.path.dirname(os.path.abspath(__file__))

# User input for just the file name
fileName = input("Please type the name of the payroll file you wish to process >> ")

# New variable with the directory name and the file name properly joined into one string
filePath = os.path.join(fileDir, fileName)

# WHILE loop which will test if the file exists. If not, it will prompt the user again until a valid filename is provided
while not os.path.isfile(filePath):
    fileName = input(f"Sorry! {fileName} does NoT exist!\nPlease enter a VALID payroll file name >> ")
    filePath = os.path.join(fileDir, fileName)

# Process the verified file into a local variable
print("Processing the payroll data...")
time.sleep(2)

dataFile = open(filePath, "r")

# This output section will become the HEADER of our table
print()
print("%-16s%9s%7s%11s" % ("Last Name", "Wage", "Hours", "Earnings"))
print("-" * 50)

# FOR loop that can go through the file line by line
for line in dataFile:
    # SPlit the line from the file into individual parts
    dataArray = line.split()
    # Extract the last name from dataArray and store it
    name = dataArray[0]
    # Extract the wage amount from dataArray, convert it to a float and store it
    wage = float(dataArray[1])
    # Extract the hours from dataArray, convert it to a float and store it
    hours = float(dataArray[2])
    # Next, calculate the earning for the employee and store it
    earnings = wage * hours
    # output all of that info into tabular format
    print("%-16s%9.2f%7.2f%11.2f" % (name, wage, hours, earnings))

input("\nEnd of file. Press ENTER to quit")



