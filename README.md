# Student Attendance Management System

A Python-based console application developed to efficiently record, track, and manage student attendance using persistent CSV storage. This project was created as the final group project for the Certificate Course in Python Programming at the University of Kelaniya.

## Features
- **Add New Student:** Register students with duplicate ID and empty input validation.
- **View All Students:** Display all registered students in a formatted table with a total count.
- **Search Student:** Case-insensitive search by Student ID or Name.
- **Mark Attendance:** Record daily attendance (`P` for Present, `A` for Absent) with duplicate date prevention.
- **View Attendance Records:** View all stored attendance records with readable status labels.
- **Calculate Attendance Percentage:** Automatically computes attendance percentages and flags students below 75% as `LOW`.
- **Remove Student:** Delete a student record by Student ID.

## Technologies Used
- **Language:** Python 3
- **Built-in Libraries:** `csv`, `os`
- **Data Storage:** CSV files (`students.csv`, `attendance.csv` — automatically initialized on first run)

## How to Run
1. Download or clone this repository.
2. Ensure Python 3 is installed on your computer.
3. Open a terminal/command prompt in the project folder and run:
   ```bash
   python attendance_system.py
