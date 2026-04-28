"""
启动新项目的入口脚本
"""
import typer
from agents.supervisor import SupervisorAgent

app = typer.Typer()

@app.command()
def start(name: str, requirement: str, tech_stack: str = "Next.js + FastAPI"):
    print(f"🚀 正在为项目 '{name}' 启动 AI 代码 Agent 团队...")
    
    supervisor = SupervisorAgent()
    result = supervisor.run_project(requirement, tech_stack)
    
    print("\n✅ 项目生成完成！")
    print("架构:", result.get("architecture", {}).get("system_overview", "N/A"))
    print("是否可部署:", result.get("deployment_ready"))

if __name__ == "__main__":
    app()