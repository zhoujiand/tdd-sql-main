# TDD SQL生成系统配置类
class TDDConfig:
    # LLM配置
    LLM_MODEL = ""
    API_BASE_URL = ""
    API_KEY = ""
    
    # 迭代配置
    MAX_ITERATIONS = 5
    
    # 数据库配置
    TEMP_TABLE = "tdd_test"
    DIALECT = "sqlite"
    
    # 路径配置
    PROMPTS_DIR = "../prompts"
    
    # 日志配置
    LOG_FILE = "tdd_process.log"
    LOG_LEVEL = "INFO"
