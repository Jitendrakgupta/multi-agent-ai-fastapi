from fastapi import FastAPI
from app.agents import PlannerAgent, ExecutorAgent

from app.memory import Memory

app = FastAPI()

planner = PlannerAgent()
executor = ExecutorAgent()

@app.get("/")
def home():
    return {"message": "Multi-Agent AI System Running 🚀"}

@app.post("/run-task/")
def run_task(goal: str):
    memory = Memory()

    # Planner creates plan
    tasks = planner.create_plan(goal)

    outputs = []
    for task in tasks:
        result = executor.execute(task, memory.get_context())
        memory.add(result)
        outputs.append({"task": task, "result": result})

    return {
        "goal": goal,
        "plan": tasks,
        "results": outputs,
        "final_output": memory.get_context()
    }
