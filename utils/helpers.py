# 工具函数模块
import re
import os

from utils.code_utils import clean_generated_code, is_valid_python, execute_python_script, get_dataframe_detail

def load_prompt_file(filename, prompts_dir="prompt"):
    # 加载提示词文件
    filepath = os.path.join(prompts_dir, filename)
    try:
        with open(filepath, 'r', encoding='utf8') as f:
            return f.read()
    except FileNotFoundError:
        raise Exception(f"提示词文件未找到: {filepath}")

def clean_sql_response(sql_text):
    # 清洗SQL响应中的多余标记
    sql_text = sql_text.strip()
    sql_text = re.sub(r'```sql\s*', '', sql_text)
    sql_text = re.sub(r'```\s*', '', sql_text)
    return sql_text

def get_user_confirmation(prompt_text):
    # 获取用户确认
    response = input(prompt_text).strip().lower()
    return response in ['y', 'yes']
