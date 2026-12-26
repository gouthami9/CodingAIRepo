# Module 2

from functools import partial
from pathlib import Path

from google import genai
from config import GOOGLE_API_KEY, MODEL
from md_file_writer import add_message_to_markdown_file

google_client = genai.Client(api_key=GOOGLE_API_KEY)

output_file = Path(__file__).with_name("19_dec_class.md")
write_output = partial(add_message_to_markdown_file, file_path=output_file)

write_output(clear_file=True, file_title="Module 2")


def set_response_file(questions, sub_title):
    write_output(title=sub_title)
    for each in questions:
        response = google_client.models.generate_content(model=MODEL, contents=each)
        write_output(
            message=f"**Question:** {each}\n\n**Answer:** {response.text}"
        )

write_output(
    title="Parametric vs Non-Parametric Memory",
    message=(
        "- **Parametric memory:** Information stored in the model's learned parameters.\n"
        "- **Non-parametric memory:** Information retrieved from an external source, "
        "such as a document or prompt."
    ),
)

# Parametric

questions_set_1=[
     "What is the new trend happening on insta regarding chair break, jyst in 50 words",
     "What is 6-7 treand happening on instagram? just in 50 words"

]
set_response_file(questions_set_1, sub_title="Parametric")


# Non-parametric Using Note/Prompt

questions_set_2 = [
    """
    Answer the question using only this note: \n\n Note: Trend note, Dec 2026 .
        "What is the new trend happening on insta regarding chair break, jyst in 50 words
    """,
]

set_response_file(questions=questions_set_2, sub_title="Non Parametric")

write_output(title="Sentence Transformer")

# Sentence Transformer
from sentence_transformers import SentenceTransformer

embedder = SentenceTransformer("all-MiniLM-L6-v2")

for word in ["cat","Kitten","dog","car","saxophone"]:
    token_ids = embedder.tokenizer(word,add_special_tokens=False)["input_ids"]
    write_output(
        message=f"- **{word}:** token IDs `{token_ids}`",
        )

# By providing positions

positions = [["cat",1.0], ["Kitten",1.1], ["dog",1.6], ["car",9.2]]

for pair in positions:
    position = pair[1]
    distance_from_cat = abs(position - 1.0)
    write_output(
        message=f"- **{pair[0]}:** {round(distance_from_cat, 1)} units from cat"
    )

import math

points = [["cat", 1.0,1.0], ["Kitten", 1.1,1.0], ["dog", 1.6,2.3], ["car", 7.0,8.0]]

for point in points:
    word = point[0]
    x = point[1]
    y=point[2]
    distance = math.sqrt(x-1.0)


write_output(title="Embeddings")

cat_vector = embedder.encode("cat").tolist()
kitten_vector = embedder.encode("kitten").tolist()
car_vector = embedder.encode("car").tolist()

