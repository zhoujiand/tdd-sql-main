# TDD流程编排器
from core.sql_generator import SQLGenerator
from core.validator import Validator
from core.executor import Executor
from core.llm_service import LLMService
from config.settings import TDDConfig
from utils.exceptions import TDDException, ExecutionException
from utils.helpers import load_prompt_file, get_user_confirmation

class TDDOrchestrator:
    def __init__(self):
        # 初始化TDD编排器
        self.llm_service = LLMService()
        self.sql_generator = SQLGenerator(self.llm_service)
        self.validator = Validator(self.llm_service)
        self.executor = Executor()
        self.max_iterations = TDDConfig.MAX_ITERATIONS
    
    def run(self, original_requirement):
        # 运行TDD完整流程
        current_requirement = original_requirement
        iteration_count = 0
        
        # 加载提示词文件
        target_metadata = load_prompt_file("target_metadata.prompt")
        source_metadata = load_prompt_file("source_metadata.prompt")
        test_cases = load_prompt_file("tdd_example.prompt")
        
        while iteration_count < self.max_iterations:
            iteration_count += 1
            print(f"\n{'='*50}")
            print(f"第 {iteration_count} 次迭代 (最大迭代次数: {self.max_iterations})")
            
            try:
                # 生成SQL阶段
                sql = self._generate_sql_phase(source_metadata, target_metadata, current_requirement)
                
                # 执行SQL阶段
                self._execute_sql_phase(sql)
                
                # 数据验证阶段
                validation_success = self._validation_phase(target_metadata, test_cases)
                
                if validation_success:
                    print("\n所有测试通过，SQL生成完成！")
                    return True
                
                # 优化需求
                current_requirement = self._optimize_requirement(original_requirement)
                
                if not get_user_confirmation("\n是否要根据验证结果继续优化SQL? (y/n): "):
                    print("程序结束")
                    return False
                    
            except ExecutionException as e:
                print(f"\n{str(e)}")
                if not get_user_confirmation("是否要重新生成SQL并重试? (y/n): "):
                    print("程序结束")
                    return False
                current_requirement = f"{original_requirement}\n\n上次生成的SQL执行失败，错误信息: {str(e)}\n请根据错误信息修正SQL。"
            except TDDException as e:
                print(f"\n流程异常: {str(e)}")
                return False
        
        print(f"\n已达到最大迭代次数 {self.max_iterations}，请检查SQL和测试用例。")
        return False
    
    def _generate_sql_phase(self, source_metadata, target_metadata, user_requirement):
        # SQL生成阶段
        print(f"\n{'='*50}")
        return self.sql_generator.generate(source_metadata, target_metadata, user_requirement)
    
    def _execute_sql_phase(self, sql):
        # SQL执行阶段
        print("\n" + "="*50)
        print("开始执行SQL...")
        self.executor.create_temp_table(sql)
        print("SQL执行成功")
    
    def _validation_phase(self, target_metadata, test_cases):
        # 数据验证阶段
        print("\n" + "="*50)
        
        validation_success = False
        
        while not validation_success:
            try:
                # 生成验证SQL
                validation_sql = self.validator.generate_validation_sql(target_metadata, test_cases)
                
                # 执行验证SQL
                print("\n" + "="*50)
                print("开始执行数据验证...")
                result_data = self.executor.execute(validation_sql)
                
                # 解析验证结果
                print("验证结果:")
                validation_failures = self.validator.parse_validation_results(result_data)
                
                if validation_failures:
                    print(f"\n发现 {len(validation_failures)} 个测试失败项")
                    self.validation_failures = validation_failures
                    return False
                else:
                    print("\n所有测试项通过")
                    validation_success = True
                    
            except ExecutionException as e:
                print(f"验证SQL执行失败: {str(e)}")
                if not get_user_confirmation("\n是否要重新生成验证SQL并重试? (y/n): "):
                    print("数据验证程序结束")
                    return True
        
        return True
    
    def _optimize_requirement(self, original_requirement):
        # 优化用户需求
        if hasattr(self, 'validation_failures') and self.validation_failures:
            failure_info = "\n".join(self.validation_failures)
            return f"{original_requirement}\n\n上次生成的SQL数据验证失败:\n{failure_info}\n请根据验证失败的信息优化SQL，确保所有测试项都通过。"
        return original_requirement
