# Technology Orientation: What Is Data Science & How Data Projects Work

## Introduction
This guide provides a high-level overview of Data Science. We will define its core components and trace the lifecycle of a typical data project, using our very own **Student Performance Analytics** project as the guiding example.

## What is Data Science?
Data Science is an interdisciplinary field that extracts knowledge, insights, and actionable value from raw data. It sits at the intersection of:
1. **Computer Science:** Programming (Python, R), software engineering, and database management.
2. **Mathematics & Statistics:** Probability, calculus, linear algebra, and statistical inference.
3. **Domain Expertise:** Understanding the actual industry problem (e.g., higher education administration).

---

## 5 Steps of the Data Science Project Lifecycle

Every successful machine learning application follows a standardized pipeline to go from raw numbers to actionable predictions.

### Step 1: Data Acquisition
*The act of finding, gathering, or creating data.*
In our project, we didn't have real student data due to privacy constraints, so we wrote a simulation.
- **Our Implementation:** `generate_data.py`. We simulated features like `commits` and `pull_requests` to establish a starting baseline.

### Step 2: Exploratory Data Analysis (EDA)
*Uncovering hidden patterns, spotting anomalies, and checking assumptions using statistical summaries and graphical representations.*
- **Our Implementation:** Found inside `analysis.py`. We analyzed grade distributions and correlation matrices. We discovered that "task completion rate" directly correlated with "final grade".

### Step 3: Feature Engineering & Pre-Processing
*Filtering out the noise and structuring data specifically for what an algorithm expects.* 
We standardized numerical inputs (like scoring communication out of 10) so the machine could interpret it fairly against larger numbers like commits.

### Step 4: Machine Learning Modeling
*Feeding the polished data to algorithms so they can "learn" without being explicitly programmed.*
We used two distinct algorithms to highlight different approaches:
- **Scikit-Learn (Random Forest):** A complex, highly accurate ensemble method that builds thousands of decision trees and combines their guesses. (Runs in `analysis.py`)
- **Native Implementation (K-Nearest Neighbors):** A from-scratch algorithm that plots all students on a graph. To predict a new student's grade, it simply looks at the 5 "nearest" students to them and picks the majority grade. (Runs in `native_analysis.py`)

### Step 5: Deployment & UI
*Transforming an invisible computer script into a usable product.*
Data science is useless if non-technical administrators can't use it.
- **Our Implementation:** We deployed a **Streamlit Web Dashboard** (`app.py`). It creates sliders so administrators can securely interact with our Random Forest model in the browser predicting outcomes instantly.

---

## Key Terms to Remember
- **Algorithm:** Provide the exact mathematical instructions for the computer to process data.
- **Training Set:** The portion of the data used to teach the model.
- **Test Set:** The segregated data used to test if the model actually learned properly (e.g., grading the algorithm).
- **Overfitting:** When a model memorizes the training data perfectly but fails entirely when given new, unseen data.

By understanding this flow, you bridge the gap between "writing code" and "building intelligent software systems".
