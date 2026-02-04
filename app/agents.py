from app.llm import call_llm

class PlannerAgent:
    def __init__(self):
        self.system_prompt = """
        You are a planning agent.
        Break the goal into step-by-step tasks.
        Do NOT execute them.
        """

    def create_plan(self, goal):
        plan = call_llm(self.system_prompt, goal, temperature=0.2)
        return [t.strip() for t in plan.split("\n") if t.strip()]


class ExecutorAgent:
    def __init__(self):
        self.system_prompt = """
        You are an execution agent.
        Complete ONLY the given task.
        """

    def execute(self, task, context):
        prompt = f"Task: {task}\nPrevious Results: {context}"
        return call_llm(self.system_prompt, prompt, temperature=0.7)
