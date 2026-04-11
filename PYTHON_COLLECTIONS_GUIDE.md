# Working with Python Lists, Tuples, and Dictionaries

While integers and strings are the building blocks of data, you need containers to store mass amounts of them. In Data Science, understanding how structure your raw data into the proper Python collections is key to successful iteration.

This guide explores the three foundational Python Collections and how they apply to datasets.

---

## 1. Lists (`[ ]`)
A list is an ordered, mutable (changeable) collection of items. This is your go-to standard array.

- **When to use them:** Anytime you need to store a sequence of items that might grow, shrink, or have items updated on the fly.
- **Data Science Example:** If you recall the implementation in our `native_analysis.py` file, we read the CSV data row-by-row and stored those records in a giant List so we could easily iterate through them during the K-Nearest Neighbors calculation!
- **Code Syntax:**
  ```python
  # Defining a list of student statuses
  statuses = ["At-Risk", "Satisfactory", "Excellent"]
  
  # Accessing the first item (Zero-indexed!)
  print(statuses[0])  # Output: "At-Risk"
  
  # Adding a new status dynamically
  statuses.append("Graduated")
  ```

---

## 2. Tuples (`( )`)
A tuple is an ordered, immutable (unchangeable) collection of items. Once a tuple is born, it cannot be edited.

- **When to use them:** When you want to guarantee that a sequence of data is never accidentally modified or erased during a complex data pipeline execution. They are also slightly faster than lists and use less memory.
- **Data Science Example:** Storing the exact spatial coordinates of a data point, or storing strict configuration variables (like the dimensions of a charting figure: `figsize=(10, 8)` used in `analysis.py`).
- **Code Syntax:**
  ```python
  # Defining the dimensions of our Seaborn graph
  graph_size = (10, 8)
  
  # Accessing works identically to lists
  print(graph_size[0])  # Output: 10
  
  # graph_size[0] = 12  <-- THIS WILL CRASH (TypeError: tuple does not support assignment)
  ```

---

## 3. Dictionaries (`{ }`)
A dictionary is an unordered, mutable collection of **Key-Value pairs**. It acts like a real-world lookup dictionary.

- **When to use them:** When you need to retrieve a value incredibly fast using its label rather than guessing its numbered index. Dictionaries form the backbone of the standard JSON format used across the internet.
- **Data Science Example:** If you look inside `native_analysis.py`, we used a dictionary called `status_counts` to keep a running tally of how many students fell into each category (`{'At-Risk': 262, 'Excellent': 31}`). This avoided the nightmare of managing parallel lists!
- **Code Syntax:**
  ```python
  # Defining a dictionary acting as a single student record
  student_record = {
      "student_id": "S0001",
      "commits": 14,
      "status": "At-Risk"
  }
  
  # Looking up the commits using the string "Key"
  print(student_record["commits"])  # Output: 14
  
  # Modifying a value directly
  student_record["commits"] = 15
  ```

## Summary Rule of Thumb
- Use **Lists** `[]` for lists of identical items (e.g. tracking 500 final grades).
- Use **Tuples** `()` for "locked" data you want to protect (e.g. database connection credentials or fixed matrix sizes).
- Use **Dictionaries** `{}` for labeled data lookup where order doesn't matter (e.g. tracking a single student row mapped to their column names).
