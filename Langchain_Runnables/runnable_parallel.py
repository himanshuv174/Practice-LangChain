#This code runs two separate LangChain pipelines in parallel using a local Llama 3.2 model (via Ollama) 
# to simultaneously generate a tweet and a LinkedIn post about "AI". 
# It parses both outputs into plain strings, collects them in a dictionary, and prints each result separately.


#from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_ollama import ChatOllama
#from langchain.schema.runnable import RunnableSequence, RunnableParallel
from langchain_core.runnables import RunnableSequence, RunnableParallel

load_dotenv()

prompt1 = PromptTemplate(
    template='Generate a tweet about {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='Generate a Linkedin post about {topic}',
    input_variables=['topic']
)

model = ChatOllama(model="llama3.2", temperature=0.2) 
#model = ChatOpenAI()

parser = StrOutputParser()

parallel_chain = RunnableParallel({
    'tweet': RunnableSequence(prompt1, model, parser),
    'linkedin': RunnableSequence(prompt2, model, parser)
})

result = parallel_chain.invoke({'topic':'AI'})

print(result['tweet'])
print(result['linkedin'])

