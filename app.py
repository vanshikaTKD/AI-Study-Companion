




# # # #print("Hello Vanshika! welcome to AI Study Companion")
# # # #import dotenv import load_dotenv
# # # #load_dotenv()

# # # #pdf reading part 
# # # #pdf_path="sample/GA term1.pdf"
# # # #import pymupdf
# # # #print("PDF reader is ready")


# # # #doc=pymupdf.open(pdf_path)
# # # #text=""
# # # #for page in doc:
# # # #    text +=page.get_text()
# # #     # till here 
  
# # # #import re

# # # #def split_text(text):
# # #     #chunks=re.split(r'(?=Q\d+)',text)

# # #     #chunks=[chunk.strip() for chunk in chunks if
# # #             #chunk.strip()]

# # #       #  for i in range(0,len(text),chunk_size):
# # #       #  chunk=text[i:i+chunk_size]
# # #        # chunks.append(chunk)
       



# # #     #return chunks


# # # #chunks=split_text(text)

# # # #print("Number of chunks",len(chunks))
# # # #for i,chunk in enumerate(chunks):
# # #  #   print(f"\n---chunk {i+1}---")
# # #   #  print(chunk[:100])

# # # #print("PDF text length",len(text))
# # # #print("First chunk length",len(chunks[0]))


# # # #print("Number of chunks:",len(chunks))
# # # #print(text[:1000])

# # # #print("PDF text length",len(text))
# # # #print("Number of chunks:",len(chunks))
# # # #print("First chunk length",len(chunks[0]))

# # # #from sentence_transformers import SentenceTransformer
# # # #model =SentenceTransformer("all-MiniLM-L6-v2")

# # # #embeddings=model.encode(chunks)

# # # #print("Number of embeddings",len(embeddings))
# # # #print("Embedding size",len(embeddings[0]))

# # # #import faiss
# # # #import numpy as np
# # # #embedding_array=np.array(embeddings).astype("float32")
# # # #dimension=embedding_array.shape[1]
# # # #index=faiss.IndexFlatL2(dimension)
# # # #index.add(embedding_array)

# # # #print("FAISS index created")
# # # #print("Number of vectors in index",index.ntotal)


# # # #query=input(\n"Ask your question")
# # # #query_embedding=model.encode([query]).astype("float32")

# # # #distance,indices=index.search(query_embedding,k=3)

# # # #print("Best matching chunk")
# # # #for i in indices[0]:
# # #  #   print("\n---CHUNK---")
# # #   #  print(chunks[i])

# # #    # context="\n\n".join(chunks[i] for i in indices[0])
# # #     #print("\n---CONTEXT FOR AI---")
# # #     #print(context)





# # # #response=client.models.generate_content(
# # #  #   model="gemini-2.5-flash",
# # #  #   contents=f"""
# # #  #   Answer the user's question using the context below

# # #   #  Context:
# # #    # {context}

# # #     #Qusetion:
# # #     #{query}
# # #     #"""
# # #     #)

# # # #print("\n---FINAL ANSWER---")
# # # #print(response.text)

# # # #from dotenv import load_dotenv
# # # #import os
# # # #load_dotenv()
# # # #print("Key loaded:",bool(os.getenv("")))


# # # #print("Number of chunks",len(chunks))


# # # #print("API key loaded:",
# # #   #    bool(os.environ.get("GOOGLE_API_KEYS")))



# # # #import os
# # # #from dotenv import load_dotenv

# # # #load_dotenv()
# # # #from google import genai

# # # #client = genai.Client(
# # #  #   api_key=os.getenv("GEMINI_API_KEY")
# # # #)















# # # ## new code 



# # # import os
# # # from dotenv import load_dotenv
# # # from google import genai

# # # load_dotenv(override=True)


# # # api_key=os.getenv("GEMINI_API_KEY")

# # # print("key loaded:",bool(api_key))
# # # print("key length:",len(api_key)if api_key else 0)
# # # client=genai.Client(api_key=api_key)





# # # print("Hello Vanshika! welcome to AI Study Companion") 


# # # #pdf reading part  
# # # pdf_path="sample/GA term1.pdf" 
# # # import pymupdf 
# # # #print("PDF reader is ready") 
 
 
# # # doc=pymupdf.open(pdf_path) 
# # # text="" 
# # # for page in doc: 
# # #     text +=page.get_text() 
# # #     # till here  
   
# # # import re 
 
# # # def split_text(text): 
# # #     chunks=re.split(r'(?=Q\d+)',text) 
 
# # #     chunks=[chunk.strip() for chunk in chunks if 
# # #             chunk.strip()] 
 
# # #       #  for i in range(0,len(text),chunk_size): 
# # #       #  chunk=text[i:i+chunk_size] 
# # #        # chunks.append(chunk) 
        
 
 
 
# # #     return chunks 
 
 
# # # chunks=split_text(text) 
 
# # # #print("Number of chunks",len(chunks)) 
# # # #for i,chunk in enumerate(chunks): 
# # #  #   print(f"\n---chunk {i+1}---") 
# # #   #  print(chunk[:100]) 
 
# # # #print("PDF text length",len(text)) 
# # # #print("First chunk length",len(chunks[0])) 
 
 
# # # #print("Number of chunks:",len(chunks)) 
# # # #print(text[:1000]) 
 
# # # #print("PDF text length",len(text)) 
# # # #print("Number of chunks:",len(chunks)) 
# # # #print("First chunk length",len(chunks[0])) 
 
 
# # # from sentence_transformers import SentenceTransformer 
# # # model =SentenceTransformer("all-MiniLM-L6-v2") 
 
# # # embeddings=model.encode(chunks) 
 
# # # print("Number of embeddings",len(embeddings)) 
# # # print("Embedding size",len(embeddings[0])) 
 
# # # import faiss 
# # # import numpy as np 
# # # embedding_array=np.array(embeddings).astype("float32") 
# # # dimension=embedding_array.shape[1] 
# # # index=faiss.IndexFlatL2(dimension) 
# # # index.add(embedding_array) 
 
# # # print("FAISS index created") 
# # # print("Number of vectors in index",index.ntotal) 


 
# # # while True:
# # #     query=input("\nask your question") 
# # #     if query.lower()=="exit":
# # #         print("Goodbye")
# # #         break
# # #     query_embedding=model.encode([query]).astype("float32")
# # #     distance,indices=index.search(query_embedding,k=3) 
# # #     print("Best matching chunk") 
# # #     for i in indices[0]: 
# # #         print("\n---CHUNK---") 
# # #         print(chunks[i])

# # #         context="\n\n".join(chunks[i] for i in indices[0])

# # #         print("\n---CONTEXT FOR AI---")
# # #         print(context)

# # #         response=client.models.generate_content( 
# # #             model="gemini-3.6-flash", 
# # #             contents=f""" 
            
# # #             Answer the user's question using the context below 
            
# # #             Rules:
# # #             1.First check the content for the answer.
# # #             2.If the answe#r is present, answer using context.
# # #             3.If the question is present but its answer is blank or  missing answer,
# # #             answer using your genral knowladge.
# # #             4.If you are not sure clearly say not sure.
             
# # #                Context:
# # #                {context}
               
# # #                Qusetion:
# # #                {query}
# # #                """ 
# # #                )
# # #     print("\n---FINAL ANSWER---")
# # #     print(response.text)



















# # ### new new code 



# # import os
# # from dotenv import load_dotenv
# # from google import genai

# # load_dotenv(override=True)

# # api_key = os.getenv("GEMINI_API_KEY")

# # print("key loaded:", bool(api_key))
# # print("key length:", len(api_key) if api_key else 0)

# # client = genai.Client(api_key=api_key)

# # print("Hello Vanshika! welcome to AI Study Companion")


# # # pdf reading part
# # #pdf_path = "sample/GA term1.pdf"
# # # from pathlib import Path
# # # import fitz
# # # pdf_folder=Path("sample")
# # # pdf_files=list(pdf_folder.glob("*.pdf"))
# # # print(f"Found{len(pdf_files)} PDF files.")

# # # for pdf in pdf_files:
# # #     print("Reading:",pdf.name)


# # from pathlib import Path
# # import pymupdf

# # pdf_folder = Path("sample")
# # pdf_files = list(pdf_folder.glob("*.pdf"))

# # print(f"Found {len(pdf_files)} PDF files.")

# # text = ""

# # for pdf in pdf_files:
# #     print("Reading:", pdf.name)

# #     doc = pymupdf.open(pdf)

# #     for page in doc:
# #         text += page.get_text()

# #     doc.close()

# # # import pymupdf

# # # #print("PDF reader is ready")

# # # doc = pymupdf.open(pdf_path)

# # # text = ""

# # # for page in doc:
# # #     text += page.get_text()

# # #     # till here


# # import re

# # # old chunking 
# # # def split_text(text):
# # #     chunks = re.split(r'(?=Q\d+)', text)

# # #     chunks = [
# # #         chunk.strip()
# # #         for chunk in chunks
# # #         if chunk.strip()
# # #     ]

# # # new chunking
# # chunk_size = 500
# # overlap = 50
# # chunks = []

# # for i in range(0, len(all_text), chunk_size - overlap):
# #     chunk = all_text[i:i + chunk_size]

# #     if chunk.strip():
# #         chunks.append(chunk)

# # print("Number of chunks:", len(chunks))
  

# #     # for i in range(0,len(text),chunk_size):
# #     #     chunk=text[i:i+chunk_size]
# #     #     chunks.append(chunk)

# #     #return chunks


# # #chunks = split_text(text)


# # #print("Number of chunks",len(chunks))
# # #for i,chunk in enumerate(chunks):
# # #    print(f"\n---chunk {i+1}---")
# # #    print(chunk[:100])

# # #print("PDF text length",len(text))
# # #print("First chunk length",len(chunks[0]))

# # #print("Number of chunks:",len(chunks))
# # #print(text[:1000])

# # #print("PDF text length",len(text))
# # #print("Number of chunks:",len(chunks))
# # #print("First chunk length",len(chunks[0]))


# # from sentence_transformers import SentenceTransformer

# # model = SentenceTransformer("all-MiniLM-L6-v2")

# # embeddings = model.encode(chunks)

# # print("Number of embeddings", len(embeddings))
# # print("Embedding size", len(embeddings[0]))


# # import faiss
# # import numpy as np

# # embedding_array = np.array(embeddings).astype("float32")

# # dimension = embedding_array.shape[1]

# # index = faiss.IndexFlatL2(dimension)

# # index.add(embedding_array)

# # print("FAISS index created")
# # print("Number of vectors in index", index.ntotal)


# # # QUESTION-ANSWER LOOP

# # while True:

# #     query = input("\nask your question")

# #     if query.lower() == "exit":
# #         print("Goodbye")
# #         break

# #     query_embedding = model.encode([query]).astype("float32")

# #     distance, indices = index.search(query_embedding, k=3)

# #     print("Best matching chunk")

# #     for i in indices[0]:
# #         print("\n---CHUNK---")
# #         print(chunks[i])

# #     context = "\n\n".join(chunks[i] for i in indices[0])

# #     print("\n---CONTEXT FOR AI---")
# #     print(context)

# #     response = client.models.generate_content(
# #         model="gemini-3.6-flash",
# #         contents=f"""

# #         Answer the user's question using the context below

# #         Rules:
# #         1.First check the content for the answer.
# #         2.If the answer is present, answer using context.
# #         3.If the question is present but its answer is blank or  missing answer,
# #         answer using your genral knowladge.
# #         4.If you are not sure clearly say not sure.

# #         Context:
# #         {context}

# #         Qusetion:
# #         {query}
# #         """
# #     )

# #     print("\n---FINAL ANSWER---")
# #     print(response.text)


 






# ##### new new new code 
# import os
# from dotenv import load_dotenv
# from google import genai

# load_dotenv(override=True)

# api_key = os.getenv("GEMINI_API_KEY")

# print("Key loaded:", bool(api_key))
# print("Key length:", len(api_key) if api_key else 0)

# if not api_key:
#     print("ERROR: GEMINI_API_KEY not found in .env file.")
#     exit()

# client = genai.Client(api_key=api_key)

# print("Hello! Welcome to AI Study Companion")


# # ============================================================
# # PDF READING
# # ============================================================

# from pathlib import Path
# import pymupdf

# pdf_folder = Path("sample")
# pdf_files = list(pdf_folder.glob("*.pdf"))

# print(f"Found {len(pdf_files)} PDF files.")

# if not pdf_files:
#     print("ERROR: No PDF files found inside the sample folder.")
#     exit()

# text = ""

# for pdf in pdf_files:

#     print("Reading:", pdf.name)

#     doc = pymupdf.open(pdf)

#     for page in doc:
#         text += page.get_text()
#         text += "\n"

#     doc.close()


# print("PDF text length:", len(text))

# if not text.strip():
#     print("ERROR: No text was extracted from the PDF.")
#     exit()


# # ============================================================
# # TEXT CHUNKING
# # ============================================================

# chunk_size = 500
# overlap = 50
# chunks = []

# for i in range(0, len(text), chunk_size - overlap):

#     chunk = text[i:i + chunk_size]

#     if chunk.strip():
#         chunks.append(chunk)


# print("Number of chunks:", len(chunks))

# if not chunks:
#     print("ERROR: No chunks were created.")
#     exit()


# # ============================================================
# # CREATE EMBEDDINGS
# # ============================================================

# from sentence_transformers import SentenceTransformer

# print("Loading embedding model...")

# model = SentenceTransformer("all-MiniLM-L6-v2")

# embeddings = model.encode(chunks)

# print("Number of embeddings:", len(embeddings))
# print("Embedding size:", len(embeddings[0]))


# # ============================================================
# # CREATE FAISS INDEX
# # ============================================================

# import faiss
# import numpy as np

# embedding_array = np.array(embeddings).astype("float32")

# dimension = embedding_array.shape[1]

# index = faiss.IndexFlatL2(dimension)

# index.add(embedding_array)

# print("FAISS index created")
# print("Number of vectors in index:", index.ntotal)


# # ============================================================
# # QUESTION-ANSWER LOOP
# # ============================================================

# while True:

#     query = input("\nAsk your question: ")

#     if query.lower().strip() == "exit":

#         print("Goodbye!")

#         break


#     # Create embedding for user's question

#     query_embedding = model.encode([query]).astype("float32")


#     # Search for most relevant chunks

#     distance, indices = index.search(
#         query_embedding,
#         k=min(3, len(chunks))
#     )


#     print("\nBest matching chunks:")


#     for i in indices[0]:

#         print("\n--- CHUNK ---")

#         print(chunks[i])


#     # Combine retrieved chunks

#     context = "\n\n".join(
#         chunks[i]
#         for i in indices[0]
#     )


#     print("\n--- CONTEXT FOR AI ---")

#     print(context)


#     # ========================================================
#     # SEND CONTEXT + QUESTION TO GEMINI
#     # ========================================================

#     response = client.models.generate_content(

#         model="gemini-2.5-flash",

#         contents=f"""

# Answer the user's question using the context below.

# Rules:

# 1. First check the provided context for the answer.

# 2. If the answer is present in the context,
#    answer using the context.

# 3. If the question is present but its answer is
#    blank or missing, answer using your general knowledge.

# 4. If you are not sure, clearly say that you are not sure.

# 5. Do not invent information that is not supported
#    by the context unless Rule 3 applies.

# Context:

# {context}

# Question:

# {query}

# """
#     )


#     print("\n--- FINAL ANSWER ---")

#     print(response.text)
































##### FINAL CODE:

import os
import re
from pathlib import Path

import numpy as np
import faiss
import pymupdf
import streamlit as st

from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from google import genai


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Study Companion",
    page_icon="📚",
    layout="wide"
)


# ============================================================
# LOAD ENVIRONMENT VARIABLES
# ============================================================

load_dotenv(override=True)

api_key = os.getenv("GEMINI_API_KEY")


# ============================================================
# ERROR HANDLING - API KEY
# ============================================================

if not api_key:

    st.error(
        "GEMINI_API_KEY not found. "
        "Please add your Gemini API key to the .env file."
    )

    st.stop()


# ============================================================
# GEMINI CLIENT
# ============================================================

try:

    client = genai.Client(api_key=api_key)

except Exception as e:

    st.error(f"Unable to initialize Gemini: {e}")

    st.stop()


# ============================================================
# APPLICATION TITLE
# ============================================================

st.title("📚 AI Study Companion")

st.write(
    "Upload your study PDFs and ask questions using "
    "Retrieval-Augmented Generation (RAG)."
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("⚙️ Settings")

TOP_K = st.sidebar.slider(
    "Number of retrieved chunks",
    min_value=1,
    max_value=8,
    value=5
)

SIMILARITY_THRESHOLD = st.sidebar.slider(
    "Similarity threshold",
    min_value=0.0,
    max_value=1.0,
    value=0.20,
    step=0.05
)


# ============================================================
# LOAD EMBEDDING MODEL
# ============================================================

@st.cache_resource
def load_embedding_model():

    return SentenceTransformer(
        "all-MiniLM-L6-v2"
    )


try:

    model = load_embedding_model()

except Exception as e:

    st.error(
        f"Unable to load embedding model: {e}"
    )

    st.stop()


# ============================================================
# PDF UPLOAD
# ============================================================

uploaded_files = st.file_uploader(
    "📄 Upload one or more PDF files",
    type=["pdf"],
    accept_multiple_files=True
)


# ============================================================
# SESSION STATE
# ============================================================

if "chunks" not in st.session_state:

    st.session_state.chunks = []

if "index" not in st.session_state:

    st.session_state.index = None

if "processed_files" not in st.session_state:

    st.session_state.processed_files = []

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# TEXT CHUNKING FUNCTION
# ============================================================

def create_chunks(
    text,
    pdf_name,
    page_number,
    chunk_size=500,
    overlap=50
):

    chunks = []

    if not text.strip():

        return chunks

    step = chunk_size - overlap

    for start in range(
        0,
        len(text),
        step
    ):

        chunk_text = text[
            start:start + chunk_size
        ].strip()

        if not chunk_text:

            continue

        chunks.append({

            "text": chunk_text,

            "source": pdf_name,

            "page": page_number

        })

    return chunks


# ============================================================
# PDF PROCESSING
# ============================================================

def process_pdfs(files):

    all_chunks = []

    processed_files = []

    for uploaded_file in files:

        pdf_name = uploaded_file.name

        try:

            # ------------------------------------------------
            # Open uploaded PDF
            # ------------------------------------------------

            pdf_bytes = uploaded_file.read()

            doc = pymupdf.open(
                stream=pdf_bytes,
                filetype="pdf"
            )

            processed_files.append(
                pdf_name
            )

            # ------------------------------------------------
            # Read every page
            # ------------------------------------------------

            for page_number, page in enumerate(
                doc,
                start=1
            ):

                page_text = page.get_text()

                if not page_text.strip():

                    continue

                # --------------------------------------------
                # Create chunks
                # --------------------------------------------

                page_chunks = create_chunks(
                    page_text,
                    pdf_name,
                    page_number,
                    chunk_size=500,
                    overlap=50
                )

                all_chunks.extend(
                    page_chunks
                )

            doc.close()

        except Exception as e:

            st.warning(
                f"Could not process {pdf_name}: {e}"
            )

    return all_chunks, processed_files


# ============================================================
# BUILD FAISS INDEX
# ============================================================

def build_faiss_index(chunks):

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    # --------------------------------------------------------
    # Create embeddings
    # normalize_embeddings=True makes inner product
    # equivalent to cosine similarity
    # --------------------------------------------------------

    embeddings = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    embedding_array = np.asarray(
        embeddings,
        dtype="float32"
    )

    dimension = embedding_array.shape[1]

    # --------------------------------------------------------
    # Cosine similarity using inner product
    # --------------------------------------------------------

    index = faiss.IndexFlatIP(
        dimension
    )

    index.add(
        embedding_array
    )

    return index


# ============================================================
# PROCESS BUTTON
# ============================================================

if uploaded_files:

    if st.button(
        "🚀 Process PDFs",
        type="primary"
    ):

        with st.spinner(
            "Reading PDFs and creating FAISS index..."
        ):

            chunks, processed_files = process_pdfs(
                uploaded_files
            )

            if not chunks:

                st.error(
                    "No readable text was found "
                    "in the uploaded PDFs."
                )

                st.stop()

            try:

                index = build_faiss_index(
                    chunks
                )

                st.session_state.chunks = chunks

                st.session_state.index = index

                st.session_state.processed_files = (
                    processed_files
                )

                st.session_state.messages = []

                st.success(
                    f"Successfully processed "
                    f"{len(processed_files)} PDF(s) "
                    f"and created {len(chunks)} chunks."
                )

            except Exception as e:

                st.error(
                    f"Error while creating embeddings/index: {e}"
                )


# ============================================================
# DISPLAY PROCESSED PDF INFORMATION
# ============================================================

if st.session_state.processed_files:

    st.sidebar.success("PDFs processed successfully")

    st.sidebar.write("### 📚 Documents")

    for file_name in st.session_state.processed_files:

        st.sidebar.write(
            f"📄 {file_name}"
        )

    st.sidebar.write(
        f"**Chunks:** "
        f"{len(st.session_state.chunks)}"
    )


# ============================================================
# BETTER RETRIEVAL
# ============================================================

def retrieve_chunks(
    query,
    index,
    chunks,
    top_k=5
):

    if index is None or not chunks:

        return []

    # --------------------------------------------------------
    # Convert question into embedding
    # --------------------------------------------------------

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    ).astype("float32")

    # --------------------------------------------------------
    # Retrieve more candidates first
    # --------------------------------------------------------

    candidate_k = min(
        max(top_k * 2, 5),
        len(chunks)
    )

    scores, indices = index.search(
        query_embedding,
        candidate_k
    )

    candidates = []

    # --------------------------------------------------------
    # Basic lexical matching for reranking
    # --------------------------------------------------------

    query_words = set(
        re.findall(
            r"\b\w+\b",
            query.lower()
        )
    )

    for score, index_number in zip(
        scores[0],
        indices[0]
    ):

        if index_number < 0:

            continue

        chunk = chunks[index_number]

        chunk_words = set(
            re.findall(
                r"\b\w+\b",
                chunk["text"].lower()
            )
        )

        if query_words:

            keyword_overlap = (
                len(
                    query_words.intersection(
                        chunk_words
                    )
                )
                /
                len(query_words)
            )

        else:

            keyword_overlap = 0

        # ----------------------------------------------------
        # Combined retrieval score
        # ----------------------------------------------------

        final_score = (
            0.80 * float(score)
            +
            0.20 * keyword_overlap
        )

        candidates.append({

            "text": chunk["text"],

            "source": chunk["source"],

            "page": chunk["page"],

            "similarity": float(score),

            "final_score": final_score

        })

    # --------------------------------------------------------
    # Rerank candidates
    # --------------------------------------------------------

    candidates.sort(
        key=lambda x: x["final_score"],
        reverse=True
    )

    # --------------------------------------------------------
    # Apply similarity threshold
    # --------------------------------------------------------

    filtered = [

        item

        for item in candidates

        if item["similarity"]
        >= SIMILARITY_THRESHOLD

    ]

    # If threshold removes everything,
    # return best result instead of showing nothing.

    if not filtered and candidates:

        filtered = candidates[:1]

    return filtered[:top_k]


# ============================================================
# CREATE CONTEXT
# ============================================================

def create_context(retrieved_chunks):

    context_parts = []

    for number, chunk in enumerate(
        retrieved_chunks,
        start=1
    ):

        context_parts.append(

            f"""
SOURCE {number}

PDF:
{chunk["source"]}

PAGE:
{chunk["page"]}

CONTENT:
{chunk["text"]}
"""

        )

    return "\n\n".join(
        context_parts
    )


# ============================================================
# GEMINI ANSWER GENERATION
# ============================================================

def generate_answer(
    query,
    retrieved_chunks
):

    if not retrieved_chunks:

        return (
            "I could not find relevant information "
            "in the uploaded PDFs."
        )

    context = create_context(
        retrieved_chunks
    )

    prompt = f"""

You are an AI Study Companion.

Answer the user's question using the provided
PDF context.

IMPORTANT RULES:

1. First check the provided context.

2. If the answer is available in the context,
   answer using the context.

3. If the question is related to the uploaded
   material but the answer is missing or blank,
   you may use general knowledge.

4. Do not invent information.

5. If you are uncertain, clearly say:
   "I am not sure."

6. Give a clear and student-friendly answer.

7. Do not mention internal retrieval,
   embeddings, FAISS, or implementation details
   unless the user asks about the project.

PDF CONTEXT:

{context}

USER QUESTION:

{query}

"""

    try:

        response = client.models.generate_content(

            model="gemini-3.6-flash",

            contents=prompt

        )

        return response.text

    except Exception as e:

        return (
            f"Unable to generate an answer "
            f"because of an API error: {e}"
        )


# ============================================================
# CLEAN OUTPUT / SOURCE DISPLAY
# ============================================================

def display_sources(
    retrieved_chunks
):

    if not retrieved_chunks:

        return

    with st.expander(
        "📚 Sources used for this answer"
    ):

        for number, chunk in enumerate(
            retrieved_chunks,
            start=1
        ):

            st.markdown(
                f"""
**Source {number}:**
`{chunk["source"]}` — Page `{chunk["page"]}`

Similarity score:
`{chunk["similarity"]:.3f}`
"""
            )

            st.caption(
                chunk["text"][:300]
                +
                (
                    "..."
                    if len(chunk["text"]) > 300
                    else ""
                )
            )


# ============================================================
# CHAT HISTORY DISPLAY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )

        if (
            message["role"] == "assistant"
            and message.get("sources")
        ):

            display_sources(
                message["sources"]
            )


# ============================================================
# QUESTION INPUT
# ============================================================

if st.session_state.index is None:

    st.info(
        "👆 Upload your PDFs and click "
        "'Process PDFs' to start asking questions."
    )

else:

    query = st.chat_input(
        "Ask a question about your PDFs..."
    )

    if query:

        # ----------------------------------------------------
        # Save user question
        # ----------------------------------------------------

        st.session_state.messages.append({

            "role": "user",

            "content": query

        })

        with st.chat_message("user"):

            st.markdown(query)

        # ----------------------------------------------------
        # Retrieve relevant chunks
        # ----------------------------------------------------

        with st.chat_message("assistant"):

            with st.spinner(
                "Searching your study material..."
            ):

                retrieved_chunks = retrieve_chunks(

                    query,

                    st.session_state.index,

                    st.session_state.chunks,

                    TOP_K

                )

            # ------------------------------------------------
            # Generate answer
            # ------------------------------------------------

            with st.spinner(
                "Generating answer..."
            ):

                answer = generate_answer(

                    query,

                    retrieved_chunks

                )

            # ------------------------------------------------
            # Clean answer
            # ------------------------------------------------

            st.markdown(answer)

            # ------------------------------------------------
            # Show sources
            # ------------------------------------------------

            display_sources(
                retrieved_chunks
            )

        # ----------------------------------------------------
        # Save assistant response
        # ----------------------------------------------------

        st.session_state.messages.append({

            "role": "assistant",

            "content": answer,

            "sources": retrieved_chunks

        })


# ============================================================
# CLEAR CHAT
# ============================================================

if st.session_state.messages:

    if st.sidebar.button(
        "🗑️ Clear Chat"
    ):

        st.session_state.messages = []

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.markdown("---")

st.caption(
    "📚 AI Study Companion | "
    "RAG + FAISS + Sentence Transformers + Gemini"
)