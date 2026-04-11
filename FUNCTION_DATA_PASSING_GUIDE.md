# Passing Data into Functions and Returning Results

While basic functions are great for executing static code (like printing a standardized welcome message), the true engine of Data Science requires dynamically passing data *into* a function so it can be manipulated, and then returning the newly calculated results *out*.

This guide explores the specific mechanisms of Data Passing (Arguments/Parameters) and the Return execution natively in Python.

---

## 1. Parameters vs. Arguments
These two terms describe the exact same piece of data, just at different lifecycles of the function.

- **Parameters** are the "placeholder variables" defined when you write the function statement.
- **Arguments** are the actual, tangible pieces of data you inject when you call the function.

```python
# 'student_id' and 'commits' are PARAMETERS
def inspect_student(student_id, commits):
    if commits < 10:
        print(f"Warning: {student_id} has dangerously low commits!")

# "S0001" and 5 are ARGUMENTS
inspect_student("S0001", 5)
```

---

## 2. Advanced Parameter Types

Python provides deep flexibility in how you pass data into functions.

### A. Default / Keyword Parameters
You can assign a fallback value to a parameter! If the user forgets to pass an argument, the function will just use the default. This is wildly common in Machine Learning algorithms (e.g., Scikit-Learn functions often have 20 parameters, 18 of which use default values!).

```python
# 'threshold' has a default value of 60.0
def calculate_pass_fail(grade, threshold=60.0):
    if grade >= threshold:
        return "Pass"
    return "Fail"

calculate_pass_fail(85.0)       # Uses the default 60.0, returns "Pass"
calculate_pass_fail(85.0, 90.0) # Overwrites the threshold to 90.0! Returns "Fail"
```

### B. Positional Arguments vs Named Arguments
When passing data, Python usually expects the arguments in the exact order you defined them. However, you can explicitly name them out of order for better readability.

```python
def setup_model(algorithm, max_depth, random_state):
    pass

# Positional (Must be perfect order)
setup_model("RandomForest", 10, 42)

# Named (Order doesn't matter, extremely safe for Data Science)
setup_model(random_state=42, algorithm="RandomForest", max_depth=10)
```

---

## 3. Returning Data (`return`)

If you don't explicitly use the `return` keyword, your function technically outputs `None`. To make a function useful for a data pipeline, it needs to hand back the calculation.

- The `return` keyword instantly terminates the function. Any code written beneath a triggered `return` will never run.
- You must save the returned value into a variable, otherwise it disappears into the void!

```python
def normalize_score(raw_score):
    normalized = raw_score / 100
    return normalized

# We capture the returning data into the variable 'processed_metric'
processed_metric = normalize_score(85)
```

### Pro-Tip: Returning Multiple Values (Tuples)
A massive advantage of Python (unlike Java or C++) is that a single function can return multiple values simultaneously! It does this by automatically packaging the results into a *Tuple*.

```python
def calculate_student_metrics(commits, prs):
    total_actions = commits + prs
    ratio = commits / prs
    
    # We return TWO variables simultaneously separated by a comma
    return total_actions, ratio

# We "Unpack" the two returning values into two new target variables!
actions, commit_ratio = calculate_student_metrics(20, 4)
```

By mastering named parameters and multiple returns, you can elegantly pipe massive Pandas DataFrames into a single cleaning function, and pull out identically processed, perfectly modeled outputs ready for UI delivery!
