# 数据验证模块
from prompts.templates import VALIDATION_TEMPLATE
from core.llm_service import LLMService
from config.settings import TDDConfig
from utils.exceptions import ValidationException
import re

class Validator:
    def __init__(self, llm_service=None):
        # 初始化验证器
        self.llm_service = llm_service or LLMService()
        self.template = VALIDATION_TEMPLATE
    
    def generate_validation_sql(self, target_metadata, test_cases):
        # 生成验证SQL
        try:
            print("正在生成数据验证SQL...")
            validation_sql = ""
            for token in self.llm_service.stream_response(
                self.template,
                target_metadata=target_metadata,
                test_cases=test_cases,
                dialect=TDDConfig.DIALECT
            ):
                print(token, end='', flush=True)
                validation_sql += token
            print()
            
            # 清洗SQL
            validation_sql = validation_sql.strip()
            validation_sql = re.sub(r'```sql\s*', '', validation_sql)
            validation_sql = re.sub(r'```\s*', '', validation_sql)
            
            return validation_sql
        except Exception as e:
            raise ValidationException(f"验证SQL生成失败: {str(e)}")
    
    def parse_validation_results(self, result_data):
        # 解析验证结果
        validation_failures = []
        
        for row in result_data:
            if isinstance(row, dict):
                result_text = next(iter(row.values())) if row else ""
            else:
                result_text = row[0] if row else ""
            print(result_text)
            
            if "失败" in result_text or "FAIL" in result_text.upper():
                validation_failures.append(result_text)
        
        return validation_failures
