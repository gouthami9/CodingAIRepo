from functools import partial
from pathlib import Path

from sentence_transformers import SentenceTransformer

from google import genai
from config import GOOGLE_API_KEY, MODEL, MiniLM_EMBEDDER_MODELS
from md_file_writer import add_message_to_markdown_file
from aicoding.resources.chunks_file import story_chunks


output_file = Path(__file__).with_name("20_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=output_file)
google_client = genai.Client(api_key=GOOGLE_API_KEY)

write_output(clear_file=True, file_title="Module 2 Session 2")

# pip install -q sentence-transformers nltk langchain-text-splitters
embedder = SentenceTransformer(MiniLM_EMBEDDER_MODELS[0])


# Query -> Searcher -> LLM -> Answer
#           | |
#           Database

# question = "Hello, summarize the things on docs."
# docs = retriever.retrieve(question)
# context = format_docs(docs)
# prompt = f"Using the information below\n {context}, me the question:{question}"
# response = llm(prompt)

# Embeddings
sentences = ["this is the Sample Sentence", "Each sentence is covereted"]
embeddings = []

for sentence in sentences:
    embedding = embedder.encode(sentence)

    # write_output(
    #     title="Embedding",
    #     subtitle=f'Sentence: {sentence}',
    #     message=str(embedding)
    # )
    embeddings.append(embedding)

# Simililarty using embeddings


similarity = embedder.similarity(
    embeddings1=embeddings[0],
    embeddings2=embeddings[1],
)
write_output(
    subtitle=f"Similary between Sentences: {sentences}",
    message=str(similarity),
)


def search(embedder, question, chunks, k):
    scores = embedder.similarity(embedder.encode(question), embedder.encode(chunks))[0]
    best = scores.topk(k)
    results = []
    for score, position in zip(best.values, best.indices):
        results.append([round(float(score), 3), chunks[position]])
    return results


main_question = "I love Rubiks cube"
search_list = [
    "Rubik's cube has 6 sides.",
    "Rubiks cube can be solved by logic",
    "Muscle memory scramble into six solid colors",
]
write_output(
    title="Similarity Search Examples",
    subtitle=f"Main Question: {main_question} \n\n Search Questions: {search_list}",
)

for score, chunk in search(
    embedder,
    main_question,
    search_list,
    3,
):
    write_output(message=f"{score}, {chunk}")


# Compare the configured model with another embedding model.

paraphrase_embedder = SentenceTransformer("paraphrase-MiniLM-L3-v2")

write_output(
    title="Using different embedders for Similarity Search Examples",
    subtitle=f"Main Question: {main_question} \n\n Search Questions: {search_list}",
)
write_output(subtitle=f"embedder1: {EMBEDDER_MODEL}")

for score, chunk in search(
    embedder,
    main_question,
    search_list,
    3,
):
    write_output(message=f"{score}, {chunk}")

write_output(subtitle="embedder2: paraphrase-MiniLM-L3-v2")
for score, chunk in search(
    paraphrase_embedder,
    main_question,
    search_list,
    3,
):
    write_output(message=f"{score}, {chunk}")

# Using Chunks
write_output(subtitle="Using Chunks", include_divider=False)


for story_name, story in story_chunks.items():
    chunks = story["chunks"]
    write_output(
        message=f"### {story_name}\n\n" + "\n\n".join(chunks),
        include_divider=True,
    )

    for question in story["questions"]:
        prompt = f"Using the information below\n{search(embedder, question, chunks, 3)}, answer the question: {question}"

        response = google_client.models.generate_content(model=MODEL, contents=prompt)

        write_output(
            message=f"\n **Question:** {question}\n\n**Answer:** {response.text}"
        )
