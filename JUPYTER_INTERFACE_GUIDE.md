# Launching Jupyter Notebook and Understanding the Home Interface

Jupyter Notebooks are the bread-and-butter environment for Data Scientists. Unlike traditional Python scripts (`.py`), Notebooks (`.ipynb`) allow you to write code, render charts natively inline, and document your thoughts utilizing Markdown—all within a single web page.

This guide explains how to properly launch the server and navigate its Home Interface.

---

## 1. How to Launch Jupyter Notebook
Jupyter Notebook is not a traditional "desktop application" that you double-click. It is a local web server run via the command line.

### Execution Steps
1. Open your terminal or **Anaconda Prompt**.
2. **Crucial Step:** Use the `cd` (Change Directory) command to navigate to your specific project folder. 
   - *Example:* `cd "C:\Users\Priyamtha\sprint 3\student_performance_project"`
   - *Why?* Jupyter will use the folder you launch it in as its "home base." You cannot easily navigate "up" to parent folders once launched for security reasons.
3. Activate the environment containing your project's libraries (e.g., `conda activate student_env`).
4. Execute the launch command:
   ```bash
   jupyter notebook
   ```

### What Happens Behind the Scenes?
When you hit enter, your terminal will flood with logs. **Do not close this terminal!** Closing the terminal kills the server. 
Simultaneously, a new tab will open in your default web browser (typically pointing to `http://localhost:8888`). This is your Jupyter Home Interface.

---

## 2. Navigating the Home Interface (The Tree Dashboard)

The page you are looking at in Chrome/Firefox is known as the **Notebook Dashboard**.

### The File List
The main body of the screen displays all the files and folders residing in the directory where you typed the command. 
- You will see files like `generate_data.py`, `analysis.py`, and `student_project_data.csv`.
- Files with the `.ipynb` extension (if any exist) have a book icon. They will be **grey** if they are inactive, and **green** if they are currently running in the background.

### The Control Tabs
At the top of the interface, you typically see three tabs:
1. **Files:** The default view. Shows the directory structure.
2. **Running:** Displays a list of all actively running notebooks and terminals. This is crucial for managing your computer's memory. If a notebook is chewing up RAM, you come to this tab to click "Shutdown."
3. **Clusters:** Used for advanced parallel computing (generally ignored for beginner projects).

---

## 3. Creating Your First Notebook
1. Look to the top-right corner of the Dashboard.
2. Click the drop-down button labeled **New**.
3. Under the "Notebook" section, click **Python 3**.
4. A fresh, new browser tab will spawn. This is your active Notebook, ready for coding, data exploration, and visualization!
