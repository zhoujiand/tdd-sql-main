# 数据库工具函数
import json
import requests
import urllib3
import sqlite3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def execute_sqlite_script(sql: str, db_path: str = ":memory:") -> str:
    # 使用Python原生sqlite执行SQL查询并返回结果，SQL出错时返回错误信息
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cur = conn.cursor()
        cur.execute(sql)
        
        # 判断是否为查询语句
        if sql.strip().upper().startswith(("SELECT", "PRAGMA", "EXPLAIN")):
            result = cur.fetchall()
            result_list = [dict(row) for row in result]
            conn.close()
            return json.dumps(result_list, ensure_ascii=False) if result_list else "[]"
        else:
            # 非查询语句返回影响的行数
            conn.commit()
            affected_rows = cur.rowcount
            conn.close()
            return json.dumps({"affected_rows": affected_rows}, ensure_ascii=False)
    except Exception as e:
        return json.dumps({"error": f"执行错误: {str(e)}"}, ensure_ascii=False)
