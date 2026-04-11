# Defining and Calling Python Functions

As your data science projects grow from simple 10-line scripts into massive applications like our `student_performance_project`, writing your code in one long, continuous block becomes unreadable and unmaintainable. 

To solve this, we use **Functions**. A function is a reusable block of code designed to perform a single, specific task. 

---

## 1. Why Functions Matter in Data Science

Imagine you need to "clean" a column of data by removing missing values and standardizing text to lowercase. If you have 5 different dataframes to clean, you would have to copy and paste that messy cleaning code 5 times. 
If you later realize you made a mistake in the cleaning logic, you'd have to find and fix it in 5 different places!

**Functions** fix this. You define the cleaning logic *once* inside a function, and then simply "call" the function 5 times.

---

## 2. Defining a Function (`def`)

In Python, you define a function using the `def` keyword, followed by the function name, parentheses `()`, and a colon `:`. Everything indented beneath it belongs to the function.

### A. A Basic Function Function
```python
# DEFINING the function (The code is saved to memory, but does not run yet)
def print_greeting():
    print("Welcome to the Student Analytics Dashboard!")
```

### B. Calling the Function
To actually execute the code, you must "Call" it by writing its name followed by parentheses:
```python
# CALLING the function
print_greeting()
```

---

## 3. Passing Data via Arguments

Functions become incredibly powerful when you feed them data. Variables placed inside the definition parentheses are called **Parameters**. When you call the function and feed it actual data, that data is called an **Argument**.

**Data Science Example:**
We want to calculate a student's percentage score based on their raw points.

```python
# 'points' and 'max_points' are parameters
def calculate_exam_percentage(points, max_points):
    percentage = (points / max_points) * 100
    print(f"The student scored: {percentage}%")

# We pass in the arguments 45 and 50
calculate_exam_percentage(45, 50) 
```

---

## 4. Outputting Data with `return`

In Machine Learning, a function's job is rarely just to `print` text to the screen. Usually, a function ingests dirty data, cleans it, and **returns** the shiny new data so the rest of your script can use it.

You use the `return` keyword to pass calculated data back out of the function.

**Data Science Example:**
If we look at the structure of our native ML algorithm in `native_analysis.py`, we created a dedicated function to calculate the mathematical distance between two students.

```python
def euclidean_distance(student_a_commits, student_b_commits):
    # Calculate the mathematical difference
    distance = abs(student_a_commits - student_b_commits)
    
    # RETURN the result to whatever called this function!
    return distance

# We capture the returned float output into a new variable called 'gap'
gap = euclidean_distance(14, 28)
print(f"The commit difference is {gap}")
```

## Summary
- By breaking logic down into chunks using **`def my_function():`**, you make your ML data pipeline modular.
- Define what data the chunk needs using **Arguments** `(data)`.
- Use **`return`** to throw the processed data back into the main pipeline so the next algorithm can catch it and keep working!
