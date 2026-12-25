# Research Paper Summarizer

A Streamlit app that summarizes well-known machine learning papers using Google Gemini and LangChain. Pick a paper, a writing style and a length, then click **Submit**.

## Features

- **10 topics**, including Attention Is All You Need, Word2Vec, BERT, GPT-3, ResNet, YOLO, GANs and VAE
- **6 styles:** Beginner-friendly, Formal, Code-Oriented, Mathematical, Humorous, Concise
- **3 lengths:** Short, Medium, Long
- Prompt stored separately in `template.json`, so you can edit it without changing the code

## How it works

1. The app loads the prompt template from `template.json`.
2. Your selections fill the `{paper}`, `{style}` and `{length}` variables.
3. LangChain pipes the prompt into Gemini (`template | model`).
4. Streamlit displays the response.

## Project structure

```
.
├── app.py             # Streamlit app
├── template.json      # LangChain prompt template
├── requirements.txt   # Python dependencies
└── .env               # API key (not committed)
```

## Setup

### Prerequisites

- Python 3.10 or later
- A Google Gemini API key from [Google AI Studio](https://aistudio.google.com/)

### Installation

```bash
git clone <https://github.com/iamrahul00007/Research-Paper-Summarizer>
cd <Research-Paper-Summarizer>

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
pip install streamlit
```

### Configuration

Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_api_key_here
```

Add `.env` to your `.gitignore` so the key is never pushed to GitHub.

### Run

```bash
streamlit run app.py
```

Run this from the project folder, because `template.json` is loaded by a relative path. The app opens at `http://localhost:8501`.

## Model settings

| Setting | Value |
|---|---|
| Model | `gemini-3.8-flash` |
| Temperature | `0.7` |

## Limitations

- Only the paper's title is sent to the model, not its text. Summaries rely on the model's training knowledge, so check equations and figures against the original paper.
- The paper list is hardcoded in `app.py`.

## Future improvements

- Upload a PDF and summarize its actual contents
- Stream the response as it is generated
- Download summaries as Markdown
