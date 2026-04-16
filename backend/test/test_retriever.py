import sys
import os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from rag.retriever import retrieve

query = "How would you design a ride sharing app like Uber?"

context = retrieve(query)

print("=== Retrieved Context ===")
print(context)