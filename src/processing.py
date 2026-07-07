from ingestion import LoaderFactory,Cleaner
from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

path="../data/6.Digital Image Processing.pdf"
p1 = LoaderFactory.create(path)
# p1.text()
clean_text: str = Cleaner(p1).clean_text()

print(clean_text[:1000])

# google embedding
embeddings = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-001"
)

print("chunking")
text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=95,
    min_chunk_size=200
)
print("creating chunks")
chunks = text_splitter.create_documents([clean_text[:10000]])
print(len(chunks))
# for chunk in chunks:
#     print(chunk.page_content)
#     print("-" * 50)
texts = [chunk.page_content for chunk in chunks]
vectors = embeddings.embed_documents(texts)

print(len(vectors))         # number of chunks
print(len(vectors[0]))
print(vectors[1])# dimension of each vector

