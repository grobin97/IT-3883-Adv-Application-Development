# Program Name: Assignment5.py
# Course: IT3883/Section 01
# Student Name: Gavin Robinson
# Assignment Number: Lab#
# Due Date: 11/20/2026
# Purpose: This program creates and interacts with a SQL database to create a table, 
# read an input file and insert the data into the database, then calculate the average tempature for certain days.
# List Specific resources used to complete the assignment.
import sqlite3

# Create or connect to the database
connection = sqlite3.connect("temperatures.db")
cursor = connection.cursor()

# Create the temperature table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Temperatures (
    ID INTEGER PRIMARY KEY AUTOINCREMENT,
    Day_Of_Week TEXT,
    Temperature_Value REAL
)
""")

# Clear existing records to prevent duplicates
cursor.execute("DELETE FROM Temperatures")

# Read the file and insert temperatures
with open("Assignment5input.txt", "r") as file:
    for line in file:
        day, temperature = line.split()

        cursor.execute("""
        INSERT INTO Temperatures (Day_Of_Week, Temperature_Value)
        VALUES (?, ?)
        """, (day, float(temperature)))

# Save the records
connection.commit()

# Calculate the average temperatures for sunday and thursday
for day in ["Sunday", "Thursday"]:
    cursor.execute("""
    SELECT AVG(Temperature_Value)
    FROM Temperatures
    WHERE Day_Of_Week = ?
    """, (day,))

    average = cursor.fetchone()[0]
    print(f"Average temperature for {day}: {average:.2f}")

# Close the database
connection.close()