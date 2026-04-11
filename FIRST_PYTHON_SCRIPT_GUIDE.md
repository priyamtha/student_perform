# Creating and Running a First Python Script for Data Analysis

While Jupyter Notebooks are fantastic for exploration, standard Python scripts (`.py` files) are the backbone of automated Data Science pipelines. When you want to run a model automatically every night at 2:00 AM, you use a script.

Using our `student_performance_project` as the example, here is a breakdown of how to construct and execute a robust data analysis script.

---

## 1. The Structure of a Data Science Script

Unlike a notebook where you can run cells out of order, a Python script executes strictly from top to bottom. Therefore, it requires a rigid, logical structure:

### Phase A: Imports
Always place your external library imports at the absolute top of the file. This tells the reader immediately what tools this script relies on.
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
```

### Phase B: Data Loading & Processing
Next, ingest your raw data. Typically, you wrap this logic in a function so it can be re-used by other files later.
```python
def load_and_clean_data(filepath):
    df = pd.read_csv(filepath)
    # Perform cleaning (e.g., stripping whitespace, filling nulls)
    return df
```

### Phase C: Analysis & Output
This is where the math happens. You run your models, calculate your algorithms, and explicitly output the results (e.g., printing to the console or saving a `.png` file).
```python
def generate_insights(df):
    average_grade = df['final_grade'].mean()
    print(f"The average student final grade is: {average_grade:.2f}")
```

### Phase D: The Execution Block (The Entry Point)
This is the most critical part of a professional Python script. You should wrap the actual execution of your functions inside an `if __name__ == "__main__":` block.
```python
if __name__ == "__main__":
    print("Starting Analysis Script...")
    dataset = load_and_clean_data('student_project_data.csv')
    generate_insights(dataset)
    print("Script Complete!")
```
*Why?* Doing this ensures that if another script tries to `import load_and_clean_data`, the script won't accidentally run the entire analysis in the background!

---

## 2. Running Your Script

Once the script (let's say we saved it as `my_analysis.py`) is written, you do not use Jupyter to run it. You use the command line.

1. Open your terminal or Anaconda Prompt.
2. Navigate to your project folder using `cd`:
   ```bash
   cd "C:\Users\Priyamtha\sprint 3\student_performance_project"
   ```
3. Execute the script using the `python` command followed by the filename:
   ```bash
   python my_analysis.py
   ```

**What happens?** The terminal will instantly read the file from top to bottom, execute the functions commanded in the Execution Block, print the average grade to the console, and then return you to the command prompt line.

By bridging the gap from interactive Notebooks to procedural `.py` scripts, you graduate from "Data Explorer" to "Data Engineer!"
