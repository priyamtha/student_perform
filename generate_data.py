import csv
import random
import os
import math

def generate_synthetic_data(num_students=500, num_teams=100):
    random.seed(42)
    
    # Generate static student and team IDs
    student_ids = [f"S{str(i).zfill(4)}" for i in range(1, num_students + 1)]
    teams = [f"T{str(i).zfill(3)}" for i in range(1, num_teams + 1)]
    
    # Assign students to teams roughly equally
    student_teams = []
    for i, sid in enumerate(student_ids):
        student_teams.append(teams[i % num_teams])
        
    # Shuffle for randomness
    random.shuffle(student_teams)
    
    data = []
    headers = [
        'student_id', 'team_id', 'commits', 'pull_requests', 
        'task_completion_rate', 'peer_review_score', 'meeting_attendance', 
        'communication_score', 'final_grade', 'status'
    ]
    
    # Team synergy mapping
    team_synergy = {t: random.uniform(0.5, 1.0) for t in teams}
    
    for sid, tid in zip(student_ids, student_teams):
        # Base aptitude and effort level of the student (Box-Muller transform for normal distribution)
        u1 = random.uniform(0, 1)
        u2 = random.uniform(0, 1)
        z0 = math.sqrt(-2.0 * math.log(u1 + 1e-9)) * math.cos(2.0 * math.pi * u2)
        aptitude = max(0.1, min(1.0, 0.7 + z0 * 0.15))
        
        u1 = random.uniform(0, 1)
        u2 = random.uniform(0, 1)
        z1 = math.sqrt(-2.0 * math.log(u1 + 1e-9)) * math.cos(2.0 * math.pi * u2)
        effort = max(0.1, min(1.0, 0.6 + z1 * 0.2))
        
        synergy = team_synergy[tid]
        
        # 1. Number of Commits
        commits_lam = 20 * effort * synergy
        # simple poisson approximation
        L = math.exp(-commits_lam)
        p = 1.0
        k = 0
        while p > L:
            k += 1
            p *= random.uniform(0, 1)
        commits_base = k - 1
        commits = commits_base + random.randint(5, 15)
        
        # 2. Number of Pull Requests
        pull_requests = max(1, int(commits / random.randint(4, 7))) 
        
        # 3. Tasks Completed
        rnd_noise = random.gauss(0, 0.05)
        task_completion_rate = (0.4 * aptitude + 0.6 * effort) * synergy + rnd_noise
        task_completion_rate = round(max(0.0, min(1.0, task_completion_rate)), 2)
        
        # 4. Peer Review Score 
        peer_review_score = (0.5 * effort + 0.5 * synergy) * 10 + random.gauss(0, 1.0)
        peer_review_score = round(max(1.0, min(10.0, peer_review_score)), 1)
        
        # 5. Meeting Attendance
        meeting_attendance = min(1.0, random.gauss(effort + 0.2, 0.1))
        meeting_attendance = round(max(0.0, meeting_attendance), 2)
        
        # 6. Communication Score
        comm_score = (0.3 * effort + 0.7 * peer_review_score / 10) * 10 + random.gauss(0, 1.5)
        comm_score = round(max(0.0, min(10.0, comm_score)), 1)
        
        # FINAL Grade
        objective_score = (
            (task_completion_rate * 30) + 
            (peer_review_score * 3) + 
            (meeting_attendance * 10) + 
            (min(commits, 50) / 50 * 15) + 
            (comm_score * 1.5)
        )
        
        final_grade = objective_score + random.gauss(5, 5)
        final_grade = round(max(40.0, min(100.0, final_grade)), 1)
        
        status = 'At-Risk' if final_grade < 65 else ('Excellent' if final_grade >= 85 else 'Satisfactory')
        
        data.append({
            'student_id': sid,  'team_id': tid, 'commits': commits,
            'pull_requests': pull_requests, 'task_completion_rate': task_completion_rate,
            'peer_review_score': peer_review_score, 'meeting_attendance': meeting_attendance,
            'communication_score': comm_score, 'final_grade': final_grade, 'status': status
        })

    # Save to CSV using native CSV module
    output_path = os.path.join(os.path.dirname(__file__), 'student_project_data.csv')
    with open(output_path, mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(data)
        
    print(f"Native Data Gen: Successfully created {len(data)} records at {output_path}")

if __name__ == "__main__":
    generate_synthetic_data()
