# Structuring Python Code for Readability and Reuse

As your Machine Learning scripts transition from 50 lines to 5,000 lines, relying purely on functions isn't enough. You have to actively structure your `.py` source code so that teammates can effortlessly navigate, read, and *reuse* your logic globally across the project.

This guide handles the internal architecture of a standard Data Science Python script.

---

## 1. The Principle of Single Responsibility (DRY)
The golden rule of structuring code is **"Don't Repeat Yourself" (DRY)**. 
Every function should do exactly ONE thing. If a function is named `load_data()`, but inside the function it also cleans null values and plots a chart, it is violating the principle of single responsibility.

Break those actions into three separate functions:
1. `load_csv()`
2. `scrub_missing_data()`
3. `plot_grade_distribution()`

*Why?* If later you decide you want to plot a chart, but you *don't* want to load new data, you can simply call the `plot_grade_distribution()` function. If they were mashed together, you couldn't reuse the plotting logic independently!

---

## 2. Global Constants at the Top
Often, your script will have variables that act as config rules (e.g., the URL to a database, or the column name targeted for prediction). These should never be buried at the bottom of the file on line 850.

They should be written at the absolute top of the file as **Global Constants** (in all uppercase) so developers can easily tweak them without tearing apart the algorithm logic.

```python
import pandas as pd

# Global Constants
TARGET_COLUMN = 'final_grade'
CSV_PATH = '../data/raw/student_data.csv'

def load_data():
    return pd.read_csv(CSV_PATH)
```

---

## 3. Creating Local Utility Modules (Reusability!)
If you write an amazing function that calculates the Euclidean distance between two data points, you shouldn't copy/paste that function into every single file you create. You should make it **reusable**.

### Step A: The Utilities File
Create a file called `utils.py` inside your `/src/` folder. Place your math function there:
```python
# Inside src/utils.py

def calculate_distance(a, b):
    return abs(a - b)
```

### Step B: The Import
Now, in your completely separate `analysis.py` file, you can treat your own file like an external library!

```python
# Inside src/analysis.py

import pandas as pd
from utils import calculate_distance   # <--- Importing your own logic!

distance = calculate_distance(100, 85)
```

By isolating logic into "Modules" (files), your primary machine learning script becomes incredibly short and readable, acting essentially as a traffic cop that just routes data to your utility functions.

---

## 4. The `__main__` Scaffold
To prove that your code is reusable and testable, your scripts should almost always end with this exact block:

```python
if __name__ == "__main__":
    df = load_data()
    clean_df = scrub_missing_data(df)
    plot_grade_distribution(clean_df)
```
As covered previously, this prevents the script from running when imported, but allows you to run a full test sequence when you execute the file directly from the terminal!
