# This code uses `TextLoader` to read a poem from a local file (`cricket.txt`) and 
# prints details about the loaded document (its type, length, text content, and metadata). 
# It then passes the poem's content into a LangChain pipeline with a local Llama 3.2 model (via Ollama) to generate and print a summary.

from langchain_community.document_loaders import TextLoader
#from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

#model = ChatOpenAI()
model = ChatOllama(model="llama3.2", temperature=0.2)

prompt = PromptTemplate(
    template='Write a summary for the following poem - \n {poem}',
    input_variables=['poem']
)

parser = StrOutputParser()

loader = TextLoader('cricket.txt', encoding='utf-8')

docs = loader.load()

print(type(docs))

print(len(docs))

print(docs[0].page_content)

print(docs[0].metadata)

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))

