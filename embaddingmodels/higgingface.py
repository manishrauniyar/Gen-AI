from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(
    model_name= "sentence-transformers/all-MiniLM-L6-v2"
)

texts =[
    "hello my name is manish",
    "hello who are you"
    "can u tell me yourname "
]
# uv pip install sentence-transformers

vector = embedding.embed_documents(texts)
print(vector)
