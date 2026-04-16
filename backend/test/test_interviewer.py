import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from rag.interviewer import start_interview, continue_interview

print("=== Starting Interview ===\n")
question = start_interview("Design Uber")
print(f"Interviewer: {question}\n")

answer = "I would use a microservices architecture with a matching service and location service."
print(f"Candidate: {answer}\n")

follow_up = continue_interview(answer)
print(f"Interviewer: {follow_up}")