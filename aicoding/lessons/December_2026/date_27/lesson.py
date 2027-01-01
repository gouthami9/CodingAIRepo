import glob
import os

from functools import partial
from pathlib import Path

from bs4 import BeautifulSoup
from google import genai
from sentence_transformers import SentenceTransformer
from pinecone import Pinecone

from config import (
    API_KEY,
    PINECONE_INDEX_NAME,
    PROJECT_ROOT,
    MiniLM_EMBEDDER_MODELS,
)
from md_file_writer import add_message_to_markdown_file

COFFEE_FILES_PATH = PROJECT_ROOT / "aicoding" / "resources" / "coffee_pages"

# Initializing output file in md

output_file = Path(__file__).with_name("27_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=output_file)
# Writing Title of the File
write_output(clear_file=True, file_title="Vector Databases")

# Initializing Client and Embedder
google_client = genai.Client(api_key=API_KEY.GOOGLE.value)
all_mini_embedder = SentenceTransformer(MiniLM_EMBEDDER_MODELS.ALL_MINILM.value)
paraphrase_embedder = SentenceTransformer(
    MiniLM_EMBEDDER_MODELS.PARAPHRASE_MINILM.value
)

# Initialize the coffee pages folder and collect the HTML file paths
page_files = sorted(glob.glob(os.path.join(COFFEE_FILES_PATH, "*.html")))

all_sections = []

# for filename in page_files:
#     soup = BeautifulSoup(open(filename, encoding="utf-8").read(), "html.parser")
#     title = soup.find("h1").get_text(strip=True)
#     for heading in soup.find_all("h2"):
#         text = ""
#         for item in heading.next_siblings:
#             if item.name == "h2":
#                 break
#             if item.name is not None:
#                 text = text + " " + item.get_text(" ", strip=True)
#         all_sections.append(
#             {
#                 "page": title,
#                 "section": heading.get_text(strip=True),
#                 "text": title + ". " + text.strip(),
#             }
#         )

section_texts = []

for section in all_sections:
    section_texts.append(section["text"])

section_vectors = all_mini_embedder.encode(section_texts)

# Pinecone Database Usage

# Intialize Pinecone
pc = Pinecone(api_key=API_KEY.PINECONE.value)

if not pc.has_index(PINECONE_INDEX_NAME):
    pc.create_index(name=PINECONE_INDEX_NAME, dimension=384, metric="cosine")
table_index = pc.Index(PINECONE_INDEX_NAME)

records = []
for i in range(len(all_sections)):
    records.append(
        {
            "id": "section-" + str(i),
            "values": section_vectors[i].tolist(),
            "metadata": {
                "page": all_sections[i]["page"],
                "section": all_sections[i]["section"],
                "text": all_sections[i]["text"],
                "words": len(all_sections[i]["text"].split()),
            },
        }
    )

if records:
    table_index.upsert(vectors=records)

write_output(
    message=f"Upserted {len(records)} sections to the Pinecode Database with index_name: {PINECONE_INDEX_NAME}"
)

questions = [
    "Specied Coffee for a rainy day",
    "frothy coffee whipped by hand",
    "Herbed Coffee",
]

write_output(
    subtitle="Querying on vector Database",
)

for each_question in questions:
    k = 3
    question_vector = all_mini_embedder.encode(each_question)

    response = table_index.query(
        vector=question_vector.tolist(),
        top_k=k,
        include_metadata=True,
        filter={"section": {"$eq": "Benefits, Cautions & Practical Tips"}},
    )
    write_output(
        message=f"Question: {each_question}",
    )

    for each_match in response["matches"]:
        write_output(
            message=f"TOP {k} Matches: \n\n \t Page: {each_match['metadata']['page']} \n\n \t Section: {each_match['metadata']['section']} \n\n \t Data: {each_match['metadata']['text']}",
        )

    write_output(message=f"""
        Raw response from vector database: {response}
    """)
