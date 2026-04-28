"""
Testing Agent - 测试用例生成
"""
from langchain_core.prompts import ChatPromptTemplate
from utils.llm import get_llm

class TestingAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.2)
    
    def generate_tests(self, frontend_code: str, backend_code: str) -> list:
        prompt = ChatPromptTemplate.from_template("""
你是测试专家。请为以下代码生成测试用例。

前端代码：{frontend}
后端代码：{backend}

请列出 5-8 个关键测试用例（单元测试 + 集成测试）。
""")
        chain = prompt | self.llm
        response = chain.invoke({
            "frontend": frontend_code[:2000],
            "backend": backend_code[:2000]
        })
        return [line.strip() for line in response.content.split("\n") if line.strip()][:8]