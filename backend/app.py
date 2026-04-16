import sys
import os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))

from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from rag.interviewer import start_interview, continue_interview, get_history

app = FastAPI(title='AI System Design Interviewer')

class StartRequest(BaseModel):
    topic: str

class AnswerRequest(BaseModel):
    answer: str

@app.get("/")
def root():
    return {"message":"AI System Design Interviewer is running"}

@app.post("/start")
def start(request: StartRequest):
    if not request.topic.strip():
        raise HTTPException(status_code=400,detail="Topic cannot be empty")
    question = start_interview(request.topic)
    return {"question":question}

@app.post("/answer")
def answer(request: AnswerRequest):
    if not request.answer.strip():
        raise HTTPException(status_code=400, detail="Answer cannot be empty")
    follow_up = continue_interview(request.answer)
    return {"follow_up": follow_up}

@app.get("/history")
def history():
    return {"history": get_history()}