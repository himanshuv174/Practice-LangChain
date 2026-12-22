# This code creates a LangChain pipeline using a local Llama 3.2 model (via Ollama) 
# that first generates a joke about "cricket" and then passes that joke into a parallel step. 
# Using `RunnablePassthrough`, it preserves the original joke while simultaneously running another chain to explain it, 
# returning and printing both joke and explaination in a single dictionary.


from langchain_ollama import ChatOllama
#from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
#from langchain.schema.runnable import RunnableSequence, RunnableParallel, RunnablePassthrough
from langchain_core.runnables import RunnableSequence, RunnableParallel, RunnablePassthrough
load_dotenv()

prompt1 = PromptTemplate(
    template='Write a joke about {topic}',
    input_variables=['topic']
)

#model = ChatOpenAI()
model = ChatOllama(model="llama3.2", temperature=0.2) 

parser = StrOutputParser()

prompt2 = PromptTemplate(
    template='Explain the following joke - {text}',
    input_variables=['text']
)

joke_gen_chain = RunnableSequence(prompt1, model, parser)

parallel_chain = RunnableParallel({
    'joke': RunnablePassthrough(),
    'explanation': RunnableSequence(prompt2, model, parser)
})

final_chain = RunnableSequence(joke_gen_chain, parallel_chain)

print(final_chain.invoke({'topic':'cricket'}))