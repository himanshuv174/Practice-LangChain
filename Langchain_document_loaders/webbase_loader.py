# This code uses `WebBaseLoader` to scrape the text content from a Flipkart product URL 
# and feeds it into a LangChain pipeline with a local Llama 3.2 model (via Ollama). 
# It prompts the model to identify what product the scraped webpage is about, 
# parses the response as a plain string, and prints the answer.

from langchain_community.document_loaders import WebBaseLoader
#from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

#model = ChatOpenAI()
model = ChatOllama(model="llama3.2", temperature=0.2)


prompt = PromptTemplate(
    template='Answer the following question \n {question} from the following text - \n {text}',
    input_variables=['question','text']
)

parser = StrOutputParser()

url = 'https://www.flipkart.com/asian-running-shoes-men/p/itm8ab8b623e1236?pid=SHOHT9W6W4VWRHG3&lid=LSTSHOHT9W6W4VWRHG3PHLAUW&hl_lid=&marketplace=FLIPKART&fm=eyJ3dHAiOiJyZWNvIiwicHJwdCI6ImNscCIsIm1pZCI6ImZhY3RCYXNlZFJlY29tbWVuZGF0aW9uL3JlY2VudGx5Vmlld2VkIn0%3D&ctx=eyJkZWxpdmVyZWRCeSI6IiIsImRpc3BsYXlQcmljZSI6IjIxNzIifQ%3D%3D&pageUID=1798318549962'
loader = WebBaseLoader(url)

docs = loader.load()


chain = prompt | model | parser

print(chain.invoke({'question':'What is the product that we are talking about?', 'text':docs[0].page_content}))