# Qdrant RAG Basic Project

A beginner-friendly Retrieval-Augmented Generation (RAG) project built using Python and Qdrant Cloud. This project demonstrates how to convert text into vector embeddings, store them in a vector database, and retrieve relevant information using semantic search.

## 🚀 Project Overview

This project uses a restaurant menu dataset containing 30 food items.

It allows users to enter a natural-language query and retrieves the most relevant menu items based on semantic similarity.

For example:

**Query:** `vegetarian dishes`

The system searches the vector database and returns the most relevant results along with their descriptions, prices, and similarity scores.

## 🛠️ Technologies Used

- Python
- Qdrant Cloud
- Qdrant Python Client
- Sentence Transformers (`all-MiniLM-L6-v2`)
- Vector Embeddings
- Semantic Search
- Python Dotenv

## ⚙️ Project Structure

```text
RagBasicProject/
│
├── indexing.py       # Creates collection and inserts menu data
├── searching.py      # Performs semantic search
├── .env              # Stores Qdrant credentials
├── .gitignore        # Excludes sensitive and unnecessary files
├── requirements.txt  # Project dependencies
└── README.md
```

## 🔄 How It Works

1. Connects to Qdrant Cloud.
2. Creates a vector collection named `items`.
3. Loads 30 restaurant menu records.
4. Generates vector embeddings using Qdrant Cloud inference.
5. Stores embeddings and metadata in Qdrant.
6. Accepts a natural-language search query.
7. Retrieves the top 5 relevant results using semantic similarity.

## 📦 Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd RagBasicProject
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 🔐 Environment Configuration

Create a `.env` file in the project root directory.

Add your Qdrant Cloud credentials:

```env
QDRANT_HOST="YOUR_QDRANT_CLUSTER_URL"
QDRANT_API_KEY="YOUR_QDRANT_API_KEY"
```

Replace the placeholders with your actual credentials.

**Important:** Never upload your `.env` file or API key to GitHub.

## ▶️ Run the Project

### Step 1: Index the data

```bash
python indexing.py
```

This creates the collection if necessary and inserts the 30 menu items.

### Step 2: Perform semantic search

```bash
python searching.py
```

Enter or modify the query inside `searching.py` to search for different menu items.

## 🎯 Example Query

```python
query_text = "vegetarian dishes"
```

The system retrieves the top 5 matching menu items with:

- Item name
- Similarity score
- Description
- Price

## 📚 Concepts Learned

- Understanding vector databases
- Text embeddings
- Vector storage
- Qdrant Cloud integration
- Semantic search
- Similarity scoring
- Basic RAG retrieval pipeline

## 🔮 Future Improvements

- Integrate an LLM for answer generation.
- Build a complete RAG pipeline.
- Add support for PDF and document ingestion.
- Implement a user-friendly interface.
- Improve retrieval using reranking.

## 👨‍💻 Author

**Suri Dhanush Kumar**

B.Tech CSE – Artificial Intelligence and Machine Learning Student

Aspiring AI/ML Engineer

---
