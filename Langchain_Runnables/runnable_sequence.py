#This code creates a sequential LangChain pipeline using a local Llama 3.2 model (via Ollama)
# that first generates a joke about "AI" and then passes that joke to the model again to explain it. 
# It then parses both responses as plain strings and prints the final explanation.

#from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
#from langchain.schema.runnable import RunnableSequence
from langchain_core.runnables import RunnableSequence

load_dotenv()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

model = ChatOllama(model="llama3.2", temperature=0.2) 

#model = ChatOpenAI()

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

chain = RunnableSequence(prompt1, model, parser, prompt2, model, parser)

print(chain.invoke({'topic':'AI'}))