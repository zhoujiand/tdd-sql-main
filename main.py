# TDD SQL生成系统主入口
from core.tdd_orchestrator import TDDOrchestrator

def main():
    # 主函数
    orchestrator = TDDOrchestrator()
    
    # 初始用户需求
    original_requirement = "帮我写一个SQL语句，实现从源表到目标表的字段映射"
    
    # 运行TDD流程
    orchestrator.run(original_requirement)

if __name__ == "__main__":
    main()
