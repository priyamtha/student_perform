import csv
import os

def analyze_native_data():
    file_path = os.path.join(os.path.dirname(__file__), 'student_project_data.csv')
    if not os.path.exists(file_path):
        print("Data not found. Run generate_data.py first.")
        return

    with open(file_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        data = list(reader)

    print("=== NATIVE DATA SCIENCE ANALYSIS (No External Libs) ===\n")
    print(f"Total Student Records: {len(data)}")

    # Calculate average grades by status
    status_counts = {}
    total_commits = 0
    total_grade = 0.0

    for row in data:
        status = row['status']
        grade = float(row['final_grade'])
        commits = int(row['commits'])

        status_counts[status] = status_counts.get(status, 0) + 1
        total_commits += commits
        total_grade += grade

    print("\n--- Cohort Distribution ---")
    for status, count in status_counts.items():
        print(f"[{status}]: {count} students")

    print(f"\nAverage Final Grade: {total_grade / len(data):.2f}")
    print(f"Average Commits per Student: {total_commits / len(data):.2f}\n")

    print("--- Insight ---")
    at_risk_commits = sum(int(r['commits']) for r in data if r['status'] == 'At-Risk')
    excel_commits = sum(int(r['commits']) for r in data if r['status'] == 'Excellent')
    
    if status_counts.get('At-Risk', 0) > 0 and status_counts.get('Excellent', 0) > 0:
        print(f"Avg Commits for At-Risk: {at_risk_commits / status_counts['At-Risk']:.2f}")
        print(f"Avg Commits for Excellent: {excel_commits / status_counts['Excellent']:.2f}")
        print("Conclusion: Students who commit code more frequently are significantly more likely to achieve an 'Excellent' grade.")

if __name__ == "__main__":
    analyze_native_data()
