
# CPS4002 - Password Security

## Project Description

This project investigates password security using
mathematical calculations and Python.

It calculates password-space sizes, guessing probabilities,
guessing times and the effect of a five-attempt account lockout.

It also creates three graphs to show the relationship
between password length and security.

## Project Structure

- graphs/ : Contains the three generated graphs.
- src/ : Contains the Python source code.
- calculations.py : Mathematical calculations.
- visualisations.py : Creates the graphs.
- main.py : Runs the program.

## Requirements

- Python 3
- Matplotlib

## Installation

Install the required library:

pip install -r requirements.txt

## Running the Program

Open a terminal in the main project folder.

Run:

python src/main.py

## Password Assumptions

- 26 lowercase letters.
- 26 uppercase letters.
- 10 digits.
- 10 symbols.
- 72 characters in total.
- Password lengths from 6 to 12.
- Guessing speed of 1,000,000 attempts per second.
- At least one character from each category.

## Outputs

The program displays mathematical results and verification
in the terminal.

It also generates three graphs:

1. Password space size.
2. Guessing time.
3. Probability of a correct guess.

The graphs are saved in the graphs folder.

## Module

CPS4002 - Mathematics for Computer Science
Assessment 2
