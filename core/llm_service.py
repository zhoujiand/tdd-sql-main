# LLM服务管理
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from config.settings import TDDConfig
from utils.exceptions import TDDException

class LLMService:
    def __init__(self, api_key=None):
        # 初始化LLM服务
        self.api_key = TDDConfig.API_KEY
        self.base_url = TDDConfig.API_BASE_URL
        self.model = TDDConfig.LLM_MODEL
        
        self.llm = ChatOpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            model=self.model
        )
        self.parser = StrOutputParser()
    
    def stream_response(self, prompt, **kwargs):
        # 流式生成响应
        try:
            chain = prompt | self.llm | self.parser
            response = ""
            for token in chain.stream(kwargs):
                response += token
                yield token
            return response
        except Exception as e:
            raise TDDException(f"LLM调用失败: {str(e)}")
