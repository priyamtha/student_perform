# Verifying Python, Conda, and Jupyter Installation

After completing your development structure setup, you must verify that your core data science toolkit—**Python, Conda, and Jupyter**—is correctly installed, linked, and accessible via the command line.

This short guide walks you through the 3 quick tests to confirm your machine is ready for data science development.

---

## 1. Verifying Python
Python is the core engine running the code. We need to verify that your machine recognizes the keyword `python` and routes it to the correct engine version.

1. Open your terminal (Mac/Linux) or **Anaconda Prompt** (Windows).
2. Type the following command and hit Enter:
   ```bash
   python --version
   ```
3. **Expected Output:** You should see a response like `Python 3.10.x` or `Python 3.11.x`. If it says "command not found" or lists a `Python 2.x` version, you are either in the wrong terminal or Anaconda was not added to your environment successfully.

---

## 2. Verifying Conda
Conda is the package manager that installs Data Science libraries securely. We need to verify Conda is active.

1. In the same terminal, type:
   ```bash
   conda --version
   ```
2. **Expected Output:** It should return something like `conda 23.5.0`.
3. **Bonus Output - Check your Environments:** To see where your code lives, type:
   ```bash
   conda env list
   ```
   *You should see a `base` environment and any custom environments (like the simulated `student_env`) you created.*

---

## 3. Verifying Jupyter Notebook/Lab
Jupyter Notebooks (`.ipynb`) are the primary development playground for Data Scientists to perform Exploratory Data Analysis incrementally. Anaconda installs Jupiter automatically.

1. Let's make sure it launches. Ensure you are in your desired project directory, then type:
   ```bash
   jupyter notebook
   ```
   *(Alternatively, type `jupyter lab` for the modern tabular interface).*
2. **Expected Output:** The command line will print several server initialization lines, and **your default web browser will automatically open** to `http://localhost:8888`.
3. You will see a file explorer tree matching the folder you typed the command in. You should be able to click "New" -> "Python 3" notebook successfully.

**If all three commands respond as expected, your local machine's data science environment is completely validated and ready for coding!**
