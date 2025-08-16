from app.vectorization import VectorService
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = """
        You are an expert in architecture informatique

        Here are some relevant reviews: {reviews}

        here is the question to answer: {question} 
    """
prompt = ChatPromptTemplate.from_template(template)

class LLMService:
    
    def ask(question: str)->str:
        pass

    

class LLMServiceOllama(LLMService):
    def __init__(self, vector_service: VectorService ,model):
        super().__init__()
        self.__model = OllamaLLM(model=model)
        self.chain = prompt | self.__model
        self._vector_service = vector_service
    
    def ask(self,question: str)-> str:
        #reviews = retriever.invoke(question)
        reviews = self._vector_service.retrieve(question)
        result = self.chain.invoke({"reviews": reviews, "question":question})
        return result

