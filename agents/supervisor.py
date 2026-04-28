"""
Supervisor Agent - 项目总协调与代码审查
"""
from workflows.multi_agent_workflow import build_code_agent_team

class SupervisorAgent:
    def __init__(self):
        self.graph = build_code_agent_team()
    
    def run_project(self, requirement: str, tech_stack: str = "Next.js + FastAPI"):
        print(f"🚀 启动新项目: {requirement}")
        
        initial_state = {
            "requirement": requirement,
            "tech_stack": tech_stack,
            "architecture": {},
            "frontend_code": "",
            "backend_code": "",
            "tests": [],
            "review_comments": [],
            "deployment_ready": False
        }
        
        result = self.graph.invoke(initial_state)
        return result