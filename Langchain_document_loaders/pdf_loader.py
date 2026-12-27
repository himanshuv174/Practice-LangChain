# This code uses `PyPDFLoader` to read a local PDF file (`dl-curriculum.pdf`) and 
# load each page as a separate LangChain `Document` object. It then prints the total number of pages, 
# the text content of the first page (`docs[0]`), and the metadata of the second page (`docs[1]`).


from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')

docs = loader.load()

print(len(docs))

print(docs[0].page_content)
print(docs[1].metadata)