=====================================================================================
TASK 1
=====================================================================================
This project is a basic rule-based chatbot implemented in Python. It demonstrates how to build a conversational program that responds to user input using simple if-else logic.

The chatbot runs in the terminal and can handle greetings, basic questions, and exit commands.

======================================================================================
Features
Greeting responses: Recognizes words like hello, hi, hey, greetings.

Simple Q&A: Answers questions such as:

"How are you?"

"What is your name?"

"Help"

Exit commands: Ends the conversation when the user types exit, quit, bye, or goodbye.

Default response: Handles unrecognized input gracefully.


Tech Stack
Python 3 (core language)

Terminal/Command Prompt (for interaction)


How to Run
Save the code in a file named chatbot.py.

Open a terminal and navigate to the folder where the file is saved.

bash
cd path\to\your\folder
Run the chatbot:

bash
python chatbot.py

========================================================================================
TASK 2
========================================================================================
Project Overview
This project demonstrates how to build a basic classification model using the Iris dataset. The Iris dataset is a classic dataset in machine learning, containing measurements of iris flowers and their species labels.

The workflow covers the essential steps of supervised learning:

Loading the dataset from a local file path

Exploring the dataset to understand its structure

Splitting the data into training and testing sets

Training a classification model (Logistic Regression)

Evaluating the model using accuracy


What the Code Does
Import libraries: Uses pandas for data handling, scikit-learn for machine learning.

Load dataset: Reads iris.csv from your local folder (C:\Users\DELL\Desktop\DecodeLAB\iris.csv).

Inspect data: Prints the first few rows and dataset info to understand features and target labels.

Prepare features and target: Splits the dataset into X (features: sepal length, sepal width, petal length, petal width) and y (target: species).

Train/test split: Divides the data into training (80%) and testing (20%) sets.

Model training: Fits a Logistic Regression classifier on the training data.

Prediction: Uses the trained model to predict species on the test set.

Evaluation: Calculates and prints the accuracy score to measure performance.

How to Run
cd C:\Users\DELL\Desktop\DecodeLAB
python iris_classification.py


Output will show:

First 5 rows of the dataset

Dataset info

Model accuracy


=====================================================================================
TASK 3
=====================================================================================

Simple Recommendation System

A beginner-friendly recommendation system built with Python.  
It takes user input (interests or choices), matches preferences using simple logic, and displays recommended items.



Features
Collects user preferences (e.g., movies, sports, music).
Matches preferences with available items using logic/pattern matching.
Displays personalized recommendations.



Requirements
Python 3.x installed on your system



How to Run
1. Clone this repository:
 bash
   git clone https://github.com/your-username/recommendation-system.git
