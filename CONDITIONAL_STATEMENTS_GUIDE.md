# Writing Conditional Statements for Data Logic

Data Science relies on routing logic based on math. If an algorithm calculates a grade and has to decide what category to slot it into, it uses **Conditional Statements**.

Conditions are basically the "decision-making brain" of a Python script. 

---

## 1. The Power of "If"
The `if` statement is the foundation of data logic. It evaluates a mathematical or comparative expression. If that expression is `True`, it runs the code block nested beneath it. If it is `False`, it ignores it entirely.

**Data Science Example:**
Imagine an administrator looping through grades. They only want to trigger an email alert when a student fails.
  
```python
student_score = 45

if student_score < 60:
    print("Warning: This student is At-Risk!")
```

---

## 2. Handling Alternatives with "Else"
What if we want to run a specific action when the condition fails? Instead of writing two different `if` statements, we use `else`.

**Data Science Example:**
During the dataset generation phase (`generate_data.py`), we often have to randomly assign attributes.
  
```python
import random

is_engaged = random.choice([True, False])

if is_engaged == True:
    status = "Satisfactory"
else:
    status = "At-Risk"
```

---

## 3. Multiple Branches with "Elif"
Data rarely falls cleanly into just two buckets. When you need to test multiple conditions sequentially, you utilize `elif` (Else-If). Python will check them in top-to-bottom order and execute the *first* one that rings true, skipping the rest.

**Data Science Example:**
Translating the continuous numerical `final_grade` float into our strict categorical 3-tier `status` column.

```python
final_grade = 88.5

if final_grade >= 85.0:
    status = "Excellent"
elif final_grade >= 60.0:
    # This runs if the grade is between 60.0 and 84.9
    status = "Satisfactory"
else:
    # This is the "catch-all" bucket for everything under 60.0
    status = "At-Risk"
```

---

## 4. Compound Conditions (And / Or)
To make your algorithms smarter, you need them to check two things simultaneously. You do this using `and` and `or`.

- **`and`**: BOTH conditions must be True to proceed.
- **`or`**: ONLY ONE of the conditions needs to be True to proceed.

**Data Science Example:**
A student might have a decent grade, but if they are missing meetings, they might be free-riding on the project! We caught this logic in `native_analysis.py`.

```python
grade = 70
meeting_attendance = 0.2  # 20% attendance rate

# Let's flag the Free-Rider!
if grade > 65 and meeting_attendance < 0.5:
    print("Flag Review: Grade is okay, but team contribution is critically low.")
```

By mastering `if`, `elif`, `else`, `and`, and `or`, you establish the logic required to clean dirty raw data and label predictive buckets for Machine Learning effectively.
