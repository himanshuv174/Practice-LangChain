# This code uses `DirectoryLoader` combined with `PyPDFLoader` to lazily load all PDF files 
# located inside the `books` directory one by one (saving memory compared to loading everything at once). 
# As it iterates through the resulting generator, it prints the metadata (such as the file source and page number) for each loaded PDF page.


from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader

loader = DirectoryLoader(
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

docs = loader.lazy_load()

for document in docs:
    print(document.metadata)