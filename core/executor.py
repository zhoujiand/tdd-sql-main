# 数据库执行模块
import json

from utils.db_utils import execute_sqlite_script
from config.settings import TDDConfig
from utils.exceptions import ExecutionException

class Executor:
    def __init__(self):
        # 初始化执行器
        pass

    def execute_sqlite(self, sql):
        # 执行SQLite SQL
        try:
            result_json = execute_sqlite_script(sql, "test.db")
            result_data = json.loads(result_json)
            
            if isinstance(result_data, dict) and "error" in result_data:
                raise ExecutionException(f"SQL执行失败: {result_data['error']}")
            
            return result_data
        except json.JSONDecodeError as e:
            raise ExecutionException(f"结果解析失败: {str(e)}")
        except Exception as e:
            raise ExecutionException(f"执行异常: {str(e)}")

    def execute(self, sql):
        # 根据配置执行SQL
        if TDDConfig.DIALECT == "sqlite":
            print(f"执行SQLite SQL: {sql}")
            return self.execute_sqlite(sql)

    def create_temp_table(self, sql):
        # 创建临时表
        drop_sql = f"drop table if exists {TDDConfig.TEMP_TABLE}"
        self.execute(drop_sql)
        
        create_sql = f"create table {TDDConfig.TEMP_TABLE} as {sql}"
        self.execute(create_sql)
