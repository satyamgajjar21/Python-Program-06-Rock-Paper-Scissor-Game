## Rock Paper Scissors Game Using Python

## Introduction
This project is a simple command line based Rock Paper Scissors game implemented in Python.  
The program allows a user to play against the computer where the computer makes a random choice and the result is decided using predefined rules.

This project is suitable for beginners who want to learn conditional statements user input handling and randomization in Python.

## Project Overview
The game follows a simple flow  
User enters a choice  
Computer randomly selects a choice  
Both choices are compared  
Result is displayed as Win Lose or Draw  

## Workflow of the Program
1. User inputs Rock Paper or Scissors  
2. Computer randomly selects Rock Paper or Scissors  
3. User choice and computer choice are compared  
4. Game result is displayed  

## Game Rules

### When User Chooses Rock
Rock vs Rock results in Draw  
Rock vs Paper results in Computer Win  
Rock vs Scissors results in User Win  

### When User Chooses Paper
Paper vs Paper results in Draw  
Paper vs Rock results in User Win  
Paper vs Scissors results in Computer Win  

### When User Chooses Scissors
Scissors vs Scissors results in Draw  
Scissors vs Rock results in Computer Win  
Scissors vs Paper results in User Win  

## Code Explanation

### Importing Module
The random module is used to generate the computer choice randomly.

### Defining Choices
A list stores the valid game options Rock Paper and Scissors.

### Taking User Input
The user is prompted to enter one of the valid choices.

### Computer Selection
The computer selects one option randomly from the list.

### Decision Logic
Conditional statements compare user choice and computer choice to determine the result.

## How to Run the Program
1. Ensure Python is installed  
2. Save the file as main.py  
3. Open terminal or command prompt  
4. Run the command

