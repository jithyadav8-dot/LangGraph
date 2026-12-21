from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables=['text']
)

model = ChatOpenAI(model = 'gpt-4o')

parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 | model | parser

config = {
    'tags': ['llm app', 'report generation', 'summarization'],
    'metadata': {
        'version': '1.0.0',
        'author': 'Jagajith Yadav'
    }
}

result = chain.invoke({'topic': 'Unemployment in India'}, config=config)

print(result)
