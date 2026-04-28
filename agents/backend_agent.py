"""
Backend Agent - 后端代码生成
"""
from langchain_core.prompts import ChatPromptTemplate
from utils.llm import get_llm

class BackendAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.3)
    
    def generate(self, architecture: dict) -> str:
        prompt = ChatPromptTemplate.from_template("""
你是资深后端工程师。请根据架构生成 FastAPI 后端代码。

架构：{architecture}

请生成主要路由、模型和依赖注入代码。
""")
        chain = prompt | self.llm
        response = chain.invoke({"architecture": str(architecture)})
        return response.content