"""
Frontend Agent - 前端代码生成
"""
from langchain_core.prompts import ChatPromptTemplate
from utils.llm import get_llm

class FrontendAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.4)
    
    def generate(self, architecture: dict) -> str:
        prompt = ChatPromptTemplate.from_template("""
你是资深前端工程师。请根据架构设计生成前端代码。

架构：{architecture}

请生成 Next.js + TypeScript + Tailwind 的主要页面和组件代码。
""")
        chain = prompt | self.llm
        response = chain.invoke({"architecture": str(architecture)})
        return response.content