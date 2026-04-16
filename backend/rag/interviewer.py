import os
from rag.retriever import retrieve
from llm.groq_client import ask_llm

PROMPT_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)),"prompts/interviewer.txt")

conversation_history = []

def load_prompt():
    with open(PROMPT_PATH,"r") as f:
        return f.read()

def start_interview(topic: str)->str:
    global conversation_history
    conversation_history = []
    context = retrieve(topic)
    template = load_prompt()
    
    prompt = template.replace("{topic}", topic).replace("{context}", context)

    response = ask_llm(prompt)

    conversation_history.append({"role":"system","content":response})

    return response
def continue_interview(user_input: str)->str:
    conversation_history.append({"role":"user","content":user_input})
    history_text = "\n".join([f"{'Interviewer' if m['role']=='system' else 'Candidate'}: {m['content']}"
                              for m in conversation_history])
    context = retrieve(user_input)
    prompt = f"""You are a strict but fair system design interviewer. Conversation so far:{history_text}
Additional reference material:{context}

Based on the candidate's last answer briefly evaluate it and then ask the next follow-up question.
One question only. Be consise"""
    
    response = ask_llm(prompt)
    conversation_history.append({"role":"assistant","content":response})
    return response

def get_history()-> list:
    return conversation_history
    


