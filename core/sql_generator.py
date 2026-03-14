# SQL生成模块
from prompts.templates import SQL_GENERATION_TEMPLATE
from core.llm_service import LLMService
from config.settings import TDDConfig
from utils.exceptions import SQLGenerationException

class SQLGenerator:
    def __init__(self, llm_service=None):
        # 初始化SQL生成器
        self.llm_service = llm_service or LLMService()
        self.template = SQL_GENERATION_TEMPLATE
    
    def generate(self, source_metadata, target_metadata, user_requirement):
        # 生成SQL语句
        try:
            print("正在生成SQL...")
            response = ""
            for token in self.llm_service.stream_response(
                self.template,
                dialect=TDDConfig.DIALECT,
                source_metadata=source_metadata,
                target_metadata=target_metadata,
                user_requirement=user_requirement
            ):
                print(token, end='', flush=True)
                response += token
            print()
            return response
        except Exception as e:
            raise SQLGenerationException(f"SQL生成失败: {str(e)}")
