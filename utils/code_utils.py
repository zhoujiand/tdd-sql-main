# 代码处理工具函数
import ast
import re
import subprocess
import sys
import tempfile
import os
import pandas as pd

def clean_generated_code(code: str) -> str:
    # 清洗大模型生成的Python代码，移除多余的标记和格式
    code = code.strip()
    
    code = re.sub(r'```python\s*', '', code)
    code = re.sub(r'```\s*', '', code)
    code = re.sub(r'^\s*\d+\.\s*', '', code, flags=re.MULTILINE)
    code = re.sub(r'\n\s*\n\s*\n', '\n\n', code)
    code = re.sub(r'#\s*$', '', code, flags=re.MULTILINE)
    
    return code.strip()

def is_valid_python(code: str) -> tuple[bool, str]:
    # 判断代码是否为有效的Python代码
    try:
        ast.parse(code)
        return True, "代码语法正确"
    except SyntaxError as e:
        return False, f"语法错误: {e.msg} (行 {e.lineno})"
    except Exception as e:
        return False, f"解析错误: {str(e)}"

def execute_python_script(code: str, timeout: int = 30) -> tuple[bool, str]:
    # 执行生成的Python脚本并返回结果
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
        f.write(code)
        temp_file = f.name
    
    try:
        result = subprocess.run(
            [sys.executable, temp_file],
            capture_output=True,
            text=True,
            timeout=timeout,
            encoding='utf-8'
        )
        
        if result.returncode == 0:
            output = result.stdout if result.stdout else "执行成功，无输出"
            return True, output
        else:
            error_msg = result.stderr if result.stderr else result.stdout
            return False, f"执行失败 (退出码 {result.returncode}): {error_msg}"
    except subprocess.TimeoutExpired:
        return False, f"执行超时 (超过 {timeout} 秒)"
    except Exception as e:
        return False, f"执行异常: {str(e)}"
    finally:
        if os.path.exists(temp_file):
            os.unlink(temp_file)

def get_dataframe_detail(df: pd.DataFrame) -> str:
    # 获取DataFrame的详细信息，包括字段名称、数据类型、值举例、枚举范围等
    detail = []
    detail.append(f"数据集总行数: {len(df)}")
    detail.append(f"数据集总列数: {len(df.columns)}")
    detail.append("\n字段详细信息:")
    detail.append("=" * 80)
    
    for col in df.columns:
        col_info = []
        col_info.append(f"\n字段名: {col}")
        col_info.append(f"数据类型: {df[col].dtype}")
        col_info.append(f"非空值数量: {df[col].notna().sum()}")
        col_info.append(f"空值数量: {df[col].isna().sum()}")
        
        non_null_values = df[col].dropna().head(5).tolist()
        col_info.append(f"值举例: {non_null_values}")
        
        detail.append("\n".join(col_info))
    
    return "\n".join(detail)
