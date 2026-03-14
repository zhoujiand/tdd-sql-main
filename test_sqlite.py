# SQLite测试示例
import json
from utils.db_utils import execute_sqlite_script


sql = "select * from users"
result = execute_sqlite_script(sql, "test.db")
print(f"结果: {result}\n")