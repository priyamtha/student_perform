# Creating a Project Folder Structure for Data Science Work

A messy repository is a primary reason Data Science projects fail to reach production. If a team member cannot distinguish raw data from clean data, or tell which notebook contains the final models versus experimental tests, collaboration grinds to a halt.

This guide outlines the industry-standard folder architecture that every serious Machine Learning workspace should adopt before writing a single line of code.

---

## 1. The Standard Architecture

A robust project repository should generally look like this:

```text
├── data/
│   ├── raw/               <- The original, immutable data dump.
│   └── processed/         <- Cleaned datasets ready for modeling.
├── notebooks/             <- Jupyter notebooks for exploration (*.ipynb*).
├── src/                   <- Source code for use in this project (*.py*).
│   ├── data_gen.py        <- Scripts to fetch or generate data.
│   └── model.py           <- Scripts containing algorithm logic.
├── models/                <- Saved, finalized ML models (e.g., model.pkl).
├── app.py                 <- The UI/Deployment entry point.
├── requirements.txt       <- The environment dependencies list.
└── README.md              <- The top-level project guide.
```

---

## 2. Why Segregate Files?

### A. Protecting the "Raw" Data
The golden rule of Data Science is: **Never modify the raw data directly.**
Your raw data (`data/raw/`) should be treated as read-only. If you make a mistake standardizing dates or filtering out anomalies, and you overwrite the raw file, you permanently lose the ground truth. Always read from `raw/`, apply your cleaning logic, and save the result to `data/processed/`.

### B. Notebooks vs. Source Code (`src/`)
Jupyter Notebooks are fantastic for *exploring* data, but they are terrible for *running production software*. 
- Put all of your messy, graphical EDA (Exploratory Data Analysis) inside the `notebooks/` folder.
- Once you discover a formula that works (like the random forest execution loops we wrote), move that logic into clean Python scripts in the `src/` folder. 
This allows our `app.py` script to easily import those algorithms!

---

## 3. The Top-Level "Must-Haves"

No matter how simple your folder structure gets, every project must have these two files living independently in the root directory:
1. `README.md`: If this doesn't exist, nobody knows what your code does or how to run it.
2. `requirements.txt`: If this doesn't exist, nobody can replicate the programming environment, meaning your code will error out on any computer other than your own.

*By adhering to this structure, a reviewer can open your GitHub repository and inherently understand the data lifecycle of your project without reading a single line of code!*
