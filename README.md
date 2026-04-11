# Student Performance Analytics Project

## Overview
This project helps college administrators track student project progress, team dynamics, and peer contributions across large batches. Our goal is to make evaluation processes more transparent and fair using objective metrics.

The project generates a synthetic dataset containing various metrics like commits, task completion rates, peer review scores, communication scores, and their correlation to the final grades. 

## Files in the Project
1. **`generate_data.py`**: Generates a synthetic dataset (`student_project_data.csv`) of 500 records representing student project activity.
2. **`analysis.py`**: Provides comprehensive data analysis using tools like Pandas, Scikit-learn, and Seaborn. It explores data distribution, correlation, and uses a Random Forest Regressor and Random Forest Classifier for predictive modeling. Generates numerous informative charts.
3. **`app.py`**: The fully interactive **Streamlit Web Dashboard**. Features an Exploratory Data Analysis section with charts, as well as a live ML predictor allowing users to enter custom metrics and visualize real-time grading outcomes.
4. **`native_analysis.py`**: A native Python alternative demonstrating data interpretation and basic predictive modeling without using any external libraries. A native implementation of the **K-Nearest Neighbors (KNN)** is included here to calculate status predictions based purely on Python built-ins.
5. **`requirements.txt`**: List of dependencies for running `analysis.py` and `app.py` (e.g. pandas, scikit-learn, streamlit).
6. **Generated `.png` Charts**: Graphical representations produced as part of the pipeline inside `analysis.py` (e.g., correlation matrices, grade distribution).

## How to use

Ensure you have your environment set up. If you are using the primary models and UI, install prerequisites first:
```bash
pip install -r requirements.txt
```

### 1. Generating Data
Start by generating the dataset:
```bash
python generate_data.py
```

### 2. Launch Interactive Project UI (Recommended for Exam/Demo)
To view the completed project in a modern web app format:
```bash
streamlit run app.py
```
This launches a browser-based dashboard.

### 3. Run Command-Line Analysis (Scikit-Learn/Pandas)
```bash
python analysis.py
```
This script will output evaluation metrics to the console and produce various `.png` charts capturing insights.

### 3. Run Native Python ML & Analysis
To experience pure Python data science without dependencies:
```bash
python native_analysis.py
```

## Insights
- **Technical Footprints vs Gut Feeling:** Analyzing commit counts and task completion rates enables transparent assessment of effort.
- **Peer Insights Ensure Fairness:** Peer review scoring isolates single individuals under-contributing vs the broader team.
- **Predictive ML (KNN/Random Forests):** Predicts students who are "At-Risk" early so educators can intervene before final grading.
