"""
Architecture Agent - 系统架构设计
"""
from langchain_core.prompts import ChatPromptTemplate
from utils.llm import get_llm

class ArchitectureAgent:
    def __init__(self):
        self.llm = get_llm(temperature=0.3)
    
    def design(self, requirement: str, tech_stack: str) -> dict:
        prompt = ChatPromptTemplate.from_template("""
你是资深系统架构师。请为以下需求设计完整架构。

需求：{requirement}
技术栈：{tech_stack}

请输出 JSON 格式的架构设计：
{{
  "system_overview": "系统概述",
  "database_design": "数据库设计要点",
  "api_endpoints": ["端点1", "端点2"],
  "folder_structure": "推荐目录结构",
  "key_technologies": ["技术1", "技术2"]
}}
只输出 JSON。
""")
        chain = prompt | self.llm
        response = chain.invoke({"requirement": requirement, "tech_stack": tech_stack})
        
        import json
        try:
            return json.loads(response.content)
        except:
            return {"error": "架构设计失败", "raw": response.content}