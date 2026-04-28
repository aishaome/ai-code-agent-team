"""
AI Code Agent Team - 多 Agent 协作工作流
使用 LangGraph 实现并行协作
"""

from typing import TypedDict, List, Dict, Any
from langgraph.graph import StateGraph, END
from agents.architecture_agent import ArchitectureAgent
from agents.frontend_agent import FrontendAgent
from agents.backend_agent import BackendAgent
from agents.testing_agent import TestingAgent
from agents.supervisor import SupervisorAgent

class ProjectState(TypedDict):
    requirement: str
    tech_stack: str
    architecture: Dict[str, Any]
    frontend_code: str
    backend_code: str
    tests: List[str]
    review_comments: List[str]
    deployment_ready: bool

def architecture_node(state: ProjectState) -> ProjectState:
    print("🏗️ [Architecture Agent] 设计系统架构...")
    agent = ArchitectureAgent()
    state["architecture"] = agent.design(state["requirement"], state["tech_stack"])
    return state

def frontend_node(state: ProjectState) -> ProjectState:
    print("🎨 [Frontend Agent] 生成前端代码...")
    agent = FrontendAgent()
    state["frontend_code"] = agent.generate(state["architecture"])
    return state

def backend_node(state: ProjectState) -> ProjectState:
    print("⚙️ [Backend Agent] 生成后端代码...")
    agent = BackendAgent()
    state["backend_code"] = agent.generate(state["architecture"])
    return state

def testing_node(state: ProjectState) -> ProjectState:
    print("🧪 [Testing Agent] 生成测试用例...")
    agent = TestingAgent()
    state["tests"] = agent.generate_tests(state["frontend_code"], state["backend_code"])
    return state

def supervisor_node(state: ProjectState) -> ProjectState:
    print("👁️ [Supervisor] 代码审查与协调...")
    supervisor = SupervisorAgent()
    state["review_comments"] = supervisor.review(state)
    state["deployment_ready"] = len(state["review_comments"]) == 0
    return state

def build_code_agent_team():
    workflow = StateGraph(ProjectState)
    
    workflow.add_node("architecture", architecture_node)
    workflow.add_node("frontend", frontend_node)
    workflow.add_node("backend", backend_node)
    workflow.add_node("testing", testing_node)
    workflow.add_node("supervisor", supervisor_node)
    
    workflow.set_entry_point("architecture")
    workflow.add_edge("architecture", "frontend")
    workflow.add_edge("architecture", "backend")  # 并行
    workflow.add_edge("frontend", "testing")
    workflow.add_edge("backend", "testing")
    workflow.add_edge("testing", "supervisor")
    workflow.add_edge("supervisor", END)
    
    return workflow.compile()