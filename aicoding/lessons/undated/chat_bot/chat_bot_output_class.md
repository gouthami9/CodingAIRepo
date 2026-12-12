# LangChain Google GenAI Chat Bot

## Direct Response

A **Rubik’s Cube** is a 3D combination puzzle invented in 1974 by Ernő Rubik, a Hungarian sculptor and professor of architecture. It is widely considered to be the world's best-selling puzzle toy.

Here is a breakdown of what it is and how it works:

### 1. Anatomy of the Cube
* **The Standard Cube:** A classic Rubik's Cube is a $3 \times 3 \times 3$ grid. 
* **The Pieces (Cubies):** It is made up of 26 smaller plastic cubes (and a central core mechanism that holds them together), which includes:
    * **6 Center pieces:** These have only one colored sticker facing outward and stay fixed in relation to each other, acting as the color anchor for each face.
    * **12 Edge pieces:** These have two colored stickers and sit between the corners.
    * **8 Corner pieces:** These have three colored stickers.
* **The Faces:** The standard cube has six faces, traditionally colored **White, Yellow, Red, Orange, Blue, and Green**.

### 2. How It Works
Each of the outer layers of the cube can be independently rotated, twisting the smaller pieces around. When the cube is "scrambled," the goal is to twist and turn the layers until all six faces of the cube show a single, solid color. 

Despite its simple appearance, a standard $3 \times 3 \times 3$ Rubik's Cube has **$43,252,003,274,489,856,000$** (about 43 quintillion) possible configurations, yet only **one** of those configurations is the solved state.

### 3. Variations
While the $3 \times 3$ is the original, the "Rubik's" brand and other puzzle makers have created many variations, including:
* **Pocket Cube:** $2 \times 2 \times 2$
* **Rubik's Revenge:** $4 \times 4 \times 4$
* **Professor's Cube:** $5 \times 5 \times 5$
* **Irregular shapes:** Such as Pyraminx (tetrahedron) and Megaminx (dodecahedron).

### 4. Culture and "Speedcubing"
Solving the Rubik's Cube became a massive global craze in the early 1980s. Today, there is an international competitive sport known as **Speedcubing**, where participants try to solve the cube as fast as possible. 
* The current world record for solving a standard $3 \times 3$ cube is under **4 seconds** (achieved by Max Park in 2023). 
* Algorithms (sequences of turns) are memorized by solvers to quickly move pieces to their correct locations without ruining previously solved parts.

## Response with Messages

A Rubik’s Cube is a colorful 3D puzzle. Each of its six sides has nine smaller squares. By twisting and turning the rows, the colors get scrambled. The fun challenge is to twist it back until every single side shows just one solid color. Ready to try?

## Response with Prompt

It’s a 3D puzzle! Each of the six sides has nine colored squares. The goal is to twist and turn the layers to scramble the colors, then figure out how to match all the colors back to their original solid-colored sides. It looks tricky, but it just takes practice!

## Prompt with Variables

Variables: {'length': 50, 'age': 10, 'question': "What is a Rubik's Cube?"}

Message Type - system: You are a helpful assistant. Who is friendly and explain the complex details of Rubik's Cube in simple terms limiting them to 50 words. where the you are explaining it to 10 old.

Message Type - human: What is a Rubik's Cube?

### Output

A Rubik’s Cube is a colorful 3D puzzle! The goal is to twist and turn the sides until every face is just one solid color. It looks easy, but it’s actually a tricky brain teaser with millions of wrong mixes and only one right way to solve it!

## Response with Output Parser

```json
{
  "Name": "Srithika",
  "Age": 5,
  "Email": "srithika@gmail.com"
}
```

