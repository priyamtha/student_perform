import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.model_selection import train_test_split
import os

# --- Page Config Settings ---
st.set_page_config(page_title="Student Performance API", layout="wide", page_icon="🎓")

# --- Setup Data and Model caching ---
@st.cache_data
def load_data():
    df = pd.read_csv('student_project_data.csv')
    return df

@st.cache_resource
def train_models(df):
    features = ['commits', 'pull_requests', 'task_completion_rate', 'peer_review_score', 'meeting_attendance', 'communication_score']
    X = df[features]
    y_reg = df['final_grade']
    y_clf = df['status']
    
    # Train predictors
    rf_reg = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_reg.fit(X, y_reg)
    
    rf_clf = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_clf.fit(X, y_clf)
    
    return rf_reg, rf_clf, features

# Load data and state
try:
    df = load_data()
    rf_reg, rf_clf, features = train_models(df)
except Exception as e:
    st.error(f"Error loading data. Did you run `generate_data.py`? Error: {e}")
    st.stop()

# --- Application Header ---
st.title("🎓 Student Performance & Team Dynamics Dashboard")
st.markdown("An interactive Machine Learning dashboard for viewing student analytics and predicting grading outcomes based on raw metrics.")

# --- Tab Setup ---
tab1, tab2 = st.tabs(["📊 Data & Exploratory Analysis", "🧠 Live ML Predictor"])

# ==========================================
# TAB 1: Dashboard & EDA
# ==========================================
with tab1:
    st.header("Exploratory Data Analysis (EDA)")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Students", len(df))
    col2.metric("Average Final Grade", f"{df['final_grade'].mean():.1f}")
    col3.metric("Avg Commits/Student", f"{df['commits'].mean():.1f}")
    
    st.divider()
    
    st.subheader("Data Overview")
    st.dataframe(df.head(10), use_container_width=True)
    
    st.subheader("Saved Insight Charts")
    
    # Load previously saved images if they exist
    chart_cols = st.columns(2)
    with chart_cols[0]:
        if os.path.exists("grade_distribution.png"):
            st.image("grade_distribution.png", caption="Distribution of Final Grades", use_container_width=True)
        if os.path.exists("commits_vs_grade.png"):
            st.image("commits_vs_grade.png", caption="Commits vs Final Grade", use_container_width=True)
            
    with chart_cols[1]:
        if os.path.exists("correlation_matrix.png"):
            st.image("correlation_matrix.png", caption="Correlation Matrix", use_container_width=True)
        if os.path.exists("feature_importance.png"):
            st.image("feature_importance.png", caption="Feature Importance for Grading", use_container_width=True)


# ==========================================
# TAB 2: Live Predictive Model
# ==========================================
with tab2:
    st.header("Predict Student Outcome")
    st.markdown("Adjust the metrics below to see how our Random Forest machine learning models assign a final grade and risk status.")
    
    # Input columns
    in_col1, in_col2 = st.columns(2)
    
    with in_col1:
        st.subheader("Technical Contributions")
        commits = st.slider("Number of Commits", 0, 100, 20)
        pull_requests = st.slider("Pull Requests", 0, 20, 3)
        task_completion = st.slider("Task Completion Rate", 0.0, 1.0, 0.70, 0.05)
        
    with in_col2:
        st.subheader("Soft Skills & Team Play")
        peer_review = st.slider("Peer Review Score (0-10)", 0.0, 10.0, 7.5, 0.1)
        attendance = st.slider("Meeting Attendance Rate", 0.0, 1.0, 0.85, 0.05)
        communication = st.slider("Communication Score (0-10)", 0.0, 10.0, 7.0, 0.1)
        
    # Execute Model
    st.divider()
    
    # Format input into dataframe (same format as training)
    input_data = pd.DataFrame([[commits, pull_requests, task_completion, peer_review, attendance, communication]], columns=features)
    
    pred_grade = rf_reg.predict(input_data)[0]
    pred_status = rf_clf.predict(input_data)[0]
    
    st.subheader("🤖 Machine Learning Prediction")
    
    res_col1, res_col2 = st.columns(2)
    
    with res_col1:
        st.metric("Predicted Final Grade", f"{pred_grade:.2f} / 100")
        
    with res_col2:
        if pred_status == "Excellent":
            st.success(f"Predicted Status: {pred_status}")
        elif pred_status == "Satisfactory":
            st.info(f"Predicted Status: {pred_status}")
        else:
            st.error(f"Predicted Status: {pred_status}")
            
    st.caption("Predictions are populated in real-time by a Random Forest algorithm trained on synthetic student baseline data.")
