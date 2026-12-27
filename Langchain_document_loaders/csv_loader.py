# This code uses `CSVLoader` to read data from a local CSV file (`Social_Network_Ads.csv`), 
# \converting each row into a separate LangChain `Document` object. 
# It then prints the total number of loaded documents (rows) and displays the contents and metadata of the second row (`docs[1]`).

from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='Social_Network_Ads.csv')

docs = loader.load()

print(len(docs))
print(docs[1])