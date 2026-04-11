# Writing Readable Variable Names and Comments (PEP8 Basics)

Code is read far more often than it is written. In a professional Data Science environment, writing code that *works* is not enough—you must write code that *someone else can understand six months later*.

Python enforces style guidelines through a document known as **PEP8**. PEP8 guarantees that Python code written in Tokyo looks identical to Python code written in New York. This guide breaks down the core tenets.

---

## 1. Naming Variables (`snake_case`)
One of the most immediate indicators of a Junior Developer is poor variable naming. Python does not use `camelCase` (like Java/JavaScript). Python requires **`snake_case`**.

- **The Rule:** Variables and Function names should be all lowercase, with words separated by underscores.
- **The Philosophy:** The variable name should explicitly describe the data it holds.

**Bad Examples:**
```python
x = 85.0              # What does 85 mean? Temperature? Price?
st_mk = 85.0          # Avoid cryptic abbreviations.
studentGrade = 85.0   # Not snake_case.
```

**Good Examples (PEP8 Compliant):**
```python
final_grade = 85.0
student_commits_count = 14
```

---

## 2. Naming Classes (`PascalCase`)
There is one major exception to the lowercase rule in Python. When you define a `Class` (the blueprint for a heavily customized object), you must use **PascalCase**.

- **The Rule:** Every word is capitalized, with no underscores.

**Code Syntax:**
```python
# A standard variable uses snake_case
feature_matrix = pd.DataFrame()

# A Class initialized uses PascalCase (like Scikit-Learn algorithms!)
model = RandomForestRegressor()
```

---

## 3. Comments (`#`)

Comments are non-executable lines of text written to explain *why* code exists. They are not meant to explain *what* the code does (if the code is readable, "what" it does should be obvious).

### A. Inline Comments
Use inline comments sparingly. Put two spaces after the code, then a hash `#`, then one space before the text.

```python
grade = grade - 5  # Applying the standard late penalty
```

### B. Block Comments
Used to explain complex logic that spans multiple lines. Place them directly above the block they explain.

```python
# If the student's task completion is under 20%, they automatically 
# fail the algorithm regardless of commit count to prevent free-riding.
if task_completion < 0.2:
    status = "At-Risk"
```

## 4. White Space (Breathing Room)
PEP8 dictates that code shouldn't be cramped.

- **Operators:** Always put exactly one space on either side of mathematical operators (`=`, `+`, `<`).
- **Function Spacing:** Leave two blank lines between functions to separate logical chunks visually.

**Bad Spacing:**
```python
def calc(a,b):
 return a+b
def print_it():
 print("done")
```

**Good PEP8 Spacing:**
```python
def calc(a, b):
    return a + b


def print_it():
    print("done")
```

By strictly adhering to `snake_case` and proper comment indentation, your code transforms from an amateur script into a professional, collaborative repository!
