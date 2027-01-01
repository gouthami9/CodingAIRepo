import glob
import os
from functools import partial
from pathlib import Path

from bs4 import BeautifulSoup
from google import genai
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.vectorstores.utils import maximal_marginal_relevance
from sentence_transformers import SentenceTransformer

from config import API_KEY, MiniLM_EMBEDDER_MODELS, PROJECT_ROOT
from md_file_writer import add_message_to_markdown_file

COFFEE_FILES_PATH = PROJECT_ROOT / "aicoding" / "resources" / "coffee_pages"

# Initializing output file in md
output_file = Path(__file__).with_name("26_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=output_file)
# Writing Title of the File
write_output(clear_file=True, file_title="Module 2 Session 3")

# Initializing Client and Embedder
google_client = genai.Client(api_key=API_KEY.GOOGLE.value)
all_mini_embedder = SentenceTransformer(MiniLM_EMBEDDER_MODELS.ALL_MINILM.value)
paraphrase_embedder = SentenceTransformer(
    MiniLM_EMBEDDER_MODELS.PARAPHRASE_MINILM.value
)


# Initialize the coffee pages folder and collect the HTML file paths
page_files = sorted(glob.glob(os.path.join(COFFEE_FILES_PATH, "*.html")))

page_titles = []
page_texts = []

for filename in page_files:
    with open(filename, encoding="utf-8") as f:
        soup = BeautifulSoup(f.read(), "html.parser")

    page_titles.append(soup.find("h1").get_text(strip=True))

    full_text = soup.get_text(" ", strip=True)
    page_texts.append(full_text[full_text.index("Overview") :])

print(len(page_texts), "pages loaded")
print("Each page now starts like this:", page_texts[0][:80], "...")

embedding_of_titles = all_mini_embedder.encode(page_titles)


def get_results_scores(scores, chunks, k):
    best = scores.topk(k)
    results = []
    for score, position in zip(best.values, best.indices):
        results.append([round(float(score), 3), chunks[position]])
    return results


def search(embedder, question, chunks, k):
    scores = embedder.similarity(embedder.encode(question), embedder.encode(chunks))[0]
    return get_results_scores(scores=scores, chunks=chunks, k=k)


question_1 = "frothy coffee whipped by hand"
similarity_1 = search(all_mini_embedder, question_1, page_titles, 1)

get_title_1 = similarity_1[0][1]

print(get_title_1)
write_output(
    subtitle="Getting title using Similarity",
    message=f"Question: {question_1} \n\n {similarity_1} -> {get_title_1}",
)
question_2 = "Herbed Coffee"
# Using different embedder for encoding things
same_embeddings = all_mini_embedder.similarity(
    all_mini_embedder.encode(question_2), all_mini_embedder.encode(page_titles)
)[0]
mixed_embeddings = all_mini_embedder.similarity(
    paraphrase_embedder.encode(question_2), all_mini_embedder.encode(page_titles)
)[0]

write_output(
    subtitle="Using different Embedders",
    message=f"Question: {question_2} \n\n Using Same Embedder : {get_results_scores(scores=same_embeddings,chunks=page_titles,k=1)} \n\n Using Mixed Embedders : {get_results_scores(scores=mixed_embeddings,chunks=page_titles,k=1)}",
)

# Using Splitters from Langchain

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500, chunk_overlap=10, separators=[".", "\n", "!"]
)
result_of_splitter = splitter.split_text(page_texts[0])

write_output(title="Splitters", message=result_of_splitter)

# Retriever
write_output(title="Using splitters for chunks to vector Embeddings")
question = "Which is best coffee for aroma?"

write_output(message=f"Question: {question}")

for score, heading in search(all_mini_embedder, question, page_titles, 6):
    write_output(message=f"{score}: {heading}")
