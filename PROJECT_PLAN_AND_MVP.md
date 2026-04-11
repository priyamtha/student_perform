# Project Plan & MVP Definition: Student Performance Analytics

This document serves as the formal project plan, defining the scope, timeline, and deliverables for the Student Performance Analytics data science sprint.

## 1. Problem Statement
College administrators and educators struggle to fairly evaluate individual student contributions during large-scale group projects. Because technical output and team dynamics are tracked subjectively or entirely offline, "free-riding" goes unnoticed, and high-performers are improperly graded. 

**Objective:** Build a predictive machine learning pipeline that analyzes objective metrics (Git commits, pull requests, task completion, peer reviews) to identify "At-Risk," "Satisfactory," and "Excellent" students early, creating a transparent and data-driven evaluation process.

## 2. Dataset Selection
Due to privacy constraints around real student academic records, we are generating a **synthetic baseline dataset**.
- **Data Source Structure:** A locally generated CSV file (`student_project_data.csv`) encompassing 500 records.
- **Features (Inputs):** `commits` (int), `pull_requests` (int), `task_completion_rate` (float 0-1), `peer_review_score` (float 0-10), `meeting_attendance` (float 0-1), `communication_score` (float 0-10).
- **Target Variables (Outputs):** `final_grade` (Continuous numeric 0-100) and `status` (Categorical: At-Risk, Satisfactory, Excellent).

## 3. Sprint Timeline
This project will be executed over a standard 2-week agile sprint.

- **Phase 1: Setup & Data Engineering (Days 1-3)**
  - Define schema and implement `generate_data.py`.
  - Validate the 500-record CSV constraint properties.
- **Phase 2: Exploratory Data Analysis (EDA) (Days 4-6)**
  - Generate correlation matrices testing features against the `final_grade`.
  - Produce distribution plots to ensure realistic grade spread.
- **Phase 3: Machine Learning Implementation (Days 7-10)**
  - Develop `native_analysis.py` (Algorithm from scratch: K-Nearest Neighbors).
  - Develop `analysis.py` (Scikit-Learn: Random Forest Regressor & Classifier).
- **Phase 4: Deployment & Delivery (Days 11-14)**
  - Design the `app.py` Streamlit UI Dashboard for non-technical administrators.
  - Finalize documentation (`README.md`, `PROJECT_PLAN_AND_MVP.md`).

## 4. Roles and Responsibilities
For this sprint, responsibilities are organized as follows:
- **Data Engineer:** Responsible for `generate_data.py`, ensuring the synthetic data accurately reflects realistic GitHub/academic metrics without nulls.
- **Data Scientist:** Responsible for writing `analysis.py` and `native_analysis.py`, focusing on algorithmic tuning, preventing overfitting, and deriving EDA insights. 
- **Full Stack / UI Developer:** Responsible for the `app.py` dashboard, mapping Python ML objects to interactive browser widgets (sliders/tabs) for the examiner presentation.
- **Project Manager:** Maintains Sprint timeline, enforces MVP definitions, and coordinates final documentation. *(Note: As this is a solo-presentation format, all roles are executed sequentially by the primary student project owner.)*

## 5. Minimum Viable Product (MVP) Definition
The MVP for this sprint is strictly defined to completely prevent scope creep. It MUST include:
1. **Locally runnable Data Script:** Outputting the CSV.
2. **Two Trained Models:** One predicting raw grade (Regression), one predicting risk status (Classification).
3. **Interactive UI:** A local Streamlit interface demonstrating the active model to the examiner (NO complex cloud deployment required for the MVP).

## 6. Success Metrics
The project is considered a success if it achieves the following quantitative thresholds:
1. **Model Accuracy Strategy:** The Scikit-Learn classification model must correctly predict a student's `status` (At-Risk vs Excellent) with an **accuracy of at least 80%** on the validation test set.
2. **Regression Constraint:** The Random Forest Regressor must isolate final grade predictions with an **RMSE (Root Mean Square Error) below 6.0**, representing a 6-point grading variance limit.
3. **UI Latency:** The Streamlit predictive widget must update the predicted grade in under **0.5 seconds** when input sliders are adjusted.
