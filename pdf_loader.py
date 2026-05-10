from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Langchain_Document_Loaders/dl-curriculum.pdf')

docs = loader.load()

print(docs)

print(docs[0].page_content)
print(docs[0].metadata)