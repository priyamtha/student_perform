# Using For and While Loops for Iterative Data Processing

Data Science rarely involves analyzing just one single metric. You typically have hundreds, thousands, or millions of records (like the 500 records we simulated in our CSV). Loops allow your Python script to recursively process massive datasets without manually writing the code out 500 times.

This guide explores the two fundamental loop types: **For Loops** and **While Loops**.

---

## 1. The Power of the "For" Loop

A `for` loop is used to iterate over a sequence (such as a List, a Tuple, a Dictionary, or even a Pandas DataFrame column). 

- **When to use it:** Whenever you know *exactly* how many items you need to process, or if you simply want to touch every element inside a container exactly once.
- **Data Science Example:** If you recall our `native_analysis.py` file, we had to process the CSV natively. We loaded the file into a List called `data`, and then used a `for` loop to look at every single student to calculate average commits!

### Code Syntax Example:
```python
# A simple list of grade percentages
final_grades = [88.5, 92.0, 54.2, 77.0]

total = 0

# Iterating exactly 4 times (once for every grade)
for grade in final_grades:
    # Adding the current grade into our running total
    total = total + grade

average = total / len(final_grades)
print(f"The average grade is: {average}")
```

### Pro Tip: Iterating over Dictionaries
Dictionaries are more complicated than linear arrays. To loop over them, you can ask for both the Label (`key`) and the Data (`value`) simultaneously using `.items()`.

```python
status_counts = {"Excellent": 31, "At-Risk": 262}

for status, count in status_counts.items():
    print(f"There are {count} students marked as {status}.")
```

---

## 2. The Danger of the "While" Loop

A `while` loop behaves differently. Instead of iterating over a finite container, a `while` loop runs endlessly *until a specific mathematical condition becomes False*.

- **When to use it:** Only when you do *not* know how many iterations it will take to reach a goal. For example: trying to retrieve an API payload and pinging the server every 5 seconds "while" the server returns a 404 error.
- **Why Data Scientists avoid them in processing:** They are incredibly prone to creating **Infinite Loops**, which crash your Jupyter Kernel via RAM overflow. In Data Science, you almost always iterate over bounded data (like `for row in dataframe:`).

### Code Syntax Example:

```python
# Simulating a student trying to push code to Git

push_attempts = 0
code_pushed = False

# The loop will freeze the program here until it works!
while code_pushed == False:
    push_attempts += 1
    
    if push_attempts == 3:
        print("Push Successful!")
        code_pushed = True   # <--- The Exit Condition
    else:
        print("Push Failed! Trying again...")
```

## Summary
- Lean heavily on **`for` loops** to safely and efficiently chunk through your CSV and DataFrame rows without crashing your computer.
- Only utilize **`while` loops** when waiting on an unpredictable external condition (like fetching web scrapings) and make absolutely certain you have programmed an exit condition!
