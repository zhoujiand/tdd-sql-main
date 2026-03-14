# TDD系统自定义异常类
class TDDException(Exception):
    pass

class SQLGenerationException(TDDException):
    pass

class ValidationException(TDDException):
    pass

class ExecutionException(TDDException):
    pass

class ConfigurationException(TDDException):
    pass
