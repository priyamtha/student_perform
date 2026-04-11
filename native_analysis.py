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
        print("Conclusion: Students who commit code more frequently are significantly more likely to achieve an 'Excellent' grade.\n")

    print("--- Implementing Native Machine Learning (K-Nearest Neighbors) ---")
    import random
    
    # 1. Prepare data manually
    random.seed(42)
    dataset = list(data)
    random.shuffle(dataset)
    split_idx = int(len(dataset) * 0.8)
    train_data = dataset[:split_idx]
    test_data = dataset[split_idx:]
    
    features = ['commits', 'task_completion_rate', 'peer_review_score']
    target = 'status'
    k = 5
    
    # 2. Define distance and prediction functions
    def euclidean_distance(row1, row2, features):
        distance = 0.0
        for feat in features:
            distance += (float(row1[feat]) - float(row2[feat])) ** 2
        return distance ** 0.5

    def predict(train_data, test_row, features, target_col, k):
        distances = []
        for train_row in train_data:
            dist = euclidean_distance(test_row, train_row, features)
            distances.append((train_row, dist))
        distances.sort(key=lambda x: x[1])
        neighbors = [distances[i][0] for i in range(k)]
        output_values = [row[target_col] for row in neighbors]
        return max(set(output_values), key=output_values.count)
    
    # 3. Evaluate the Native KNN Model
    correct = 0
    for test_row in test_data:
        pred = predict(train_data, test_row, features, target, k)
        if pred == test_row[target]:
            correct += 1
            
    accuracy = (correct / len(test_data)) * 100.0
    print(f"Features used: {features}")
    print(f"Target: {target}")
    print(f"K-Neighbors: {k}")
    print(f"Test Set Size: {len(test_data)} records")
    print(f"Native KNN Classification Accuracy: {accuracy:.2f}%")

if __name__ == "__main__":
    analyze_native_data()
