#Contact Tracing System#
##Project Description##

This mini project implements a simple contact tracing system using Python.
The system tracks people and their infection status, records contact events between individuals, calculates cumulative exposure time, identifies high-risk individuals, and prints a clear exposure report.

The goal of the project is to apply core Python programming concepts such as dictionaries, lists, functions, conditional logic, and data aggregation in a real-world scenario.

##Concepts Applied (Weeks 2–5)##

This project demonstrates the following concepts:

Python variables and data types

Dictionaries for structured data storage

Lists and tuples for event tracking

Functions with parameters and return values

Input validation and data cleaning

Conditional logic and loops

Aggregation of data across multiple records

Sorting data based on computed values

Printing formatted reports to the console

##Project Structure##

The repository follows the required structure:

project-root/
│
├─ contact_tracing.py
├─ README.md


File names and structure must not be changed.

##How the Program Works##
1. People & Infection Status

Each person has a name and an infection status (True or False)

Names are cleaned to remove extra spaces

Re-adding a person updates their infection status

2. Contact Events

Each contact event includes:

Two people

Duration in minutes

Invalid contacts are rejected:

Duration ≤ 0

Self-contact

Missing people are automatically added as not infected

Multiple contact events between the same people are allowed

3. Exposure & Risk Calculation

Close contact is defined as 15 minutes or more

Exposure time is accumulated across multiple contacts

A person is considered high risk if:

They had contact with an infected person

Total exposure time ≥ 15 minutes

4. Exposure Report

The program prints:

Total number of people

Total number of contact events

Number of infected people

Number of high-risk individuals

A sorted list of top exposure events

##How to Run the Program##

Ensure Python 3 is installed

Clone or download the repository

Navigate to the project directory

Run the script:

python contact_tracing.py


No external datasets or libraries are required.