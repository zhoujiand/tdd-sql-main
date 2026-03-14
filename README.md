# TDD SQL生成系统

基于测试驱动开发（TDD）方法的SQL自动生成和验证系统。

## 项目结构

```
tdd-sql-main/
├── core/                      # 核心业务逻辑
│   ├── llm_service.py        # LLM服务管理
│   ├── sql_generator.py      # SQL生成逻辑
│   ├── validator.py          # 数据验证逻辑
│   ├── executor.py           # 数据库执行
│   └── tdd_orchestrator.py   # TDD流程编排
├── prompts/                   # 提示词模板
│   └── templates.py          # 提示词模板管理
├── config/                    # 配置管理
│   └── settings.py           # 配置类
├── utils/                     # 工具函数
│   ├── exceptions.py         # 自定义异常
│   └── helpers.py            # 辅助函数
├── main.py                   # 程序入口
├── requirements.txt          # 依赖包
└── README.md                 # 项目说明
```

## 主要功能

1. **自动SQL生成**：基于源表结构、目标表结构和用户需求生成SQL
2. **数据验证**：自动生成验证SQL检查数据质量
3. **迭代优化**：根据验证结果自动优化SQL
4. **模块化设计**：各组件独立，便于维护和扩展

## 快速开始

1. 安装依赖：
```bash
uv init --python 3.10
uv sync
```

2. 配置提示词文件：
   - 将原有的提示词文件放入`../prompt/`目录

3. 运行程序：
```bash
python main.py
```

## 配置说明

在`config/settings.py`中修改配置：

```python
class TDDConfig:
    LLM_MODEL = ""          # LLM模型
    API_BASE_URL = "..."                # API地址
    MAX_ITERATIONS = 5                  # 最大迭代次数
    TEMP_TABLE = ""   # 临时表名
    DIALECT = ""                   # SQL方言
```

## 模块说明

### core/llm_service.py
LLM服务封装，提供统一的接口调用大语言模型

### core/sql_generator.py
SQL生成器，根据输入信息生成SQL语句

### core/validator.py
数据验证器，生成验证SQL并解析验证结果

### core/executor.py
数据库执行器，负责SQL的实际执行

### core/tdd_orchestrator.py
流程编排器，协调整个TDD流程的执行

## 扩展性

- 支持多种LLM模型
- 支持多种数据库方言
- 模块化设计便于功能扩展
