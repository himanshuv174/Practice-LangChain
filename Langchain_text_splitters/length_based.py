# This code uses `PyPDFLoader` to load a local PDF file (`dl-curriculum.pdf`) 
# and then uses `CharacterTextSplitter` to break the loaded documents into chunks of 200 characters with no overlap. 
# It then prints the full list of resulting document chunks followed by the text content of the second chunk (`result[1]`).


from langchain_text_splitters import CharacterTextSplitter
# from langchain.text_splitter import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,   #size of chunks
    chunk_overlap=0,  #Overlaping the characters of chunks to maintain context 
    
    separator=''    # Because CharacterTextSplitter only looks at a single separator, 
                    # if a single paragraph is 1,500 characters long and your separator is "\n\n", 
                    # it cannot split that paragraph further and will exceed your chunk_size (triggering a warning). 
                    # If you want strict enforcement without cutting words in half, set separator="" or separator=" ".
)

result = splitter.split_documents(docs)

print(result)

print(result[1].page_content)