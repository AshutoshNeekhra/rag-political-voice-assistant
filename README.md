🎙️ RAG Political Voice Assistant
An intelligent voice-based political information assistant powered by Retrieval-Augmented Generation (RAG), Qdrant, LlamaIndex, Ollama, and Mistral.

The RAG Political Voice Assistant allows users to ask political questions naturally through their voice. The system converts speech into text, retrieves relevant information from a political knowledge base, generates a context-aware response using a locally running LLM, and finally speaks the answer back to the user.

## ✨ Overview

Traditional chatbots can generate responses that sound convincing but may not have access to specific information.

This project uses Retrieval-Augmented Generation (RAG) to ground the AI's responses in a dedicated political knowledge base.

## 🔄 Complete Pipeline

```
                🎤 USER SPEAKS
                      │
                      ▼
             ┌─────────────────┐
             │  Faster-Whisper │
             │ Speech-to-Text  │
             └────────┬────────┘
                      │
                      ▼
                📝 User Query
                      │
                      ▼
             ┌─────────────────┐
             │    LlamaIndex   │
             │   RAG Pipeline  │
             └────────┬────────┘
                      │
                      ▼
             ┌─────────────────┐
             │      Qdrant     │
             │   Vector Store  │
             └────────┬────────┘
                      │
                      ▼
             🔎 Relevant Context
                      │
                      ▼
             ┌─────────────────┐
             │ Mistral +       │
             │ Ollama          │
             └────────┬────────┘
                      │
                      ▼
                💬 AI Response
                      │
                      ▼
             ┌─────────────────┐
             │      gTTS       │
             │ Text-to-Speech  │
             └────────┬────────┘
                      │
                      ▼
                  🔊 SPEAKER
```

## 🚀 Key Features

**🎤 Voice Interaction**
Ask political questions naturally through a microphone instead of typing.

**🧠 Retrieval-Augmented Generation**
The assistant retrieves relevant information from the political knowledge base before generating an answer.

**🔎 Semantic Search**
Qdrant is used as the vector database for storing and retrieving relevant information (local/embedded storage, collection `political_db`).

**🤖 Local LLM**
Mistral runs locally through Ollama, providing the language-generation component without requiring a cloud LLM API.

**🗣️ Speech Recognition**
Faster-Whisper (`small.en`, CPU inference, int8 compute type, beam size 7) converts spoken questions into text, recorded in ~10-second chunks.

**🔇 Silence Detection**
A basic amplitude check skips silent audio chunks before they're sent to Whisper.

**🔊 Text-to-Speech**
gTTS converts the generated response into speech (English) so the assistant can respond verbally.

**💭 Conversation Memory**
LlamaIndex's `ChatMemoryBuffer` (token limit: 1500) allows the assistant to maintain conversational context.

**💻 Local AI Pipeline**
The core RAG, vector retrieval, and LLM components run locally — no cloud LLM API required.

## 🧩 Technology Stack

| Technology | Role |
|---|---|
| 🐍 Python 3.11.9 | Core development |
| 🦙 LlamaIndex | RAG orchestration, document ingestion, chat engine |
| 🔎 Qdrant | Vector database (local/embedded storage) |
| 🧠 Mistral | Large Language Model |
| 🦙 Ollama | Local LLM runtime |
| 🎙️ Faster-Whisper | Speech recognition (`small.en`) |
| 🔊 gTTS | Text-to-speech (requires internet) |
| 🎧 PyAudio | Microphone input |
| 🎵 Pygame | Audio playback |

> Dropped NumPy/SciPy from this table — double check your `requirements.txt`; if your own code doesn't import them directly (beyond being pulled in by Whisper/other libs), they don't belong in the stack list.

## 🏗️ Project Architecture

```
rag-political-voice-assistant/
│
├── 📄 app.py
│   └── Microphone input, recording, silence detection,
│       Faster-Whisper speech-to-text, sends queries to
│       the assistant, forwards responses to TTS
│
├── 🔊 voice_service.py
│   └── gTTS generation, Pygame playback, temp file cleanup
│
├── 📦 requirements.txt
│   └── Python dependencies
│
├── 🚫 .gitignore
│
└── 📁 rag/
    │
    ├── 🧠 AIVoiceAssistant.py
    │   └── Qdrant connection, local vector storage,
    │       LlamaIndex setup, embeddings, vector index,
    │       Mistral/Ollama integration, chat engine,
    │       conversation memory, system prompt
    │
    └── 📚 political_data.txt
        └── Political knowledge base
```

## 🔬 How the RAG System Works

**Step 1 — Knowledge Base**
The political information is stored in `rag/political_data.txt`. LlamaIndex loads the document and prepares it for retrieval; document processing and chunking are handled by LlamaIndex's indexing pipeline (no custom chunking algorithm).

**Step 2 — Embeddings**
The document content is converted into vector representations using a local embedding model. These vectors allow the system to search for information based on semantic meaning, rather than simply matching keywords.

**Step 3 — Vector Storage**
The generated vectors are stored in Qdrant (local/embedded storage, not Qdrant Cloud or Docker). Qdrant acts as the vector database for the RAG system.

**Step 4 — User Question**
The user asks a question through the microphone, e.g. *"What government schemes are available for farmers?"* Faster-Whisper converts the speech into text.

**Step 5 — Retrieval**
The user's question is used to retrieve relevant information from the political knowledge base via LlamaIndex's context-based chat engine (`as_chat_engine(chat_mode="context")`):

```
User Question
      ↓
Semantic Search
      ↓
Qdrant
      ↓
Relevant Information
```

**Step 6 — Generation**
The retrieved information is passed to Mistral (via Ollama), which generates a response using the retrieved context.

**Step 7 — Voice Response**
The generated text is converted into speech:

```
AI Response
    ↓
gTTS
    ↓
MP3
    ↓
Pygame
    ↓
🔊 Speaker
```

## 🎯 Example Interaction

**🎤 User:** "What government schemes are available for farmers?"

**📝 Speech Recognition:** "What government schemes are available for farmers?"

**🔎 Retrieval:** The system searches the political knowledge base for relevant information.

**🤖 Generation:** Mistral generates a response based on the retrieved information.

**🔊 Final Output:** The response is converted into speech and played through the speaker.

## ⚙️ Installation

**1️⃣ Clone the Repository**
```bash
git clone https://github.com/AshutoshNeekhra/rag-political-voice-assistant.git
cd rag-political-voice-assistant
```

**2️⃣ Create a Virtual Environment**
```bash
python -m venv .venv
```
Windows PowerShell:
```bash
.venv\Scripts\Activate.ps1
```

**3️⃣ Install Dependencies**
```bash
pip install -r requirements.txt
```

## 🦙 Ollama Setup

Install Ollama and make sure it is running.

Check available models:
```bash
ollama list
```

If Mistral is not installed:
```bash
ollama pull mistral
```

Test the model:
```bash
ollama run mistral
```

The application expects the model: `mistral`

## ▶️ Run the Application

Make sure the virtual environment is activated, then run:
```bash
python app.py
```

The assistant will start listening through the microphone. Ask a political question and the system will process it through the complete RAG voice pipeline.

## 📚 Knowledge Base

The current knowledge source is `rag/political_data.txt`. The knowledge base can be updated with additional political information — after updating it, the vector database should be rebuilt so the new information becomes available to the assistant.

## 🧠 Local AI Architecture

One of the main goals of this project is to keep the core AI pipeline local.

```
┌──────────────────────────────┐
│       Local Computer         │
│                               │
│  Faster-Whisper               │
│       ↓                       │
│  LlamaIndex                   │
│       ↓                       │
│  Qdrant                       │
│       ↓                       │
│  Mistral + Ollama             │
│                               │
└──────────────────────────────┘
```

The main speech recognition, retrieval, vector storage, and LLM components do not require a cloud LLM API.

> **Note:** gTTS requires an internet connection to generate the voice output.

## 🛡️ Response Grounding

The assistant is explicitly instructed (as a political information AI voice assistant) to answer using the provided political knowledge base, and not to invent information when the answer isn't available in it. This helps reduce unsupported responses and makes the system more suitable for information retrieval tasks.

## ⚡ Performance Considerations

The project uses Faster-Whisper with CPU inference, plus Mistral through Ollama. Response time depends on the available CPU, RAM, and overall system hardware. The first execution may take additional time because required AI models need to be downloaded and initialized.

## ⚠️ Limitations

- Response speed depends on local hardware.
- The quality of responses depends on the information available in the knowledge base.
- gTTS requires internet connectivity and currently supports English only.
- Retrieval uses LlamaIndex's built-in context chat engine — no custom similarity threshold, reranking, hybrid search (e.g. BM25), or metadata filtering.
- No API layer (e.g. FastAPI) or web UI (e.g. Streamlit) — this is a local, script-based application.
- Single-document knowledge base; no multi-document upload system.
- The current version is a local prototype rather than a deployed production application.

## 🔮 Future Improvements

- 🌐 FastAPI backend
- 🖥️ Streamlit web interface
- 📄 Multiple document uploads
- 🏷️ Metadata-based retrieval
- 🎯 Advanced retrieval controls (reranking, hybrid search)
- ⚡ Streaming responses
- 🎙️ Improved voice activity detection
- 📚 Larger political knowledge bases
- 🔗 Source citations in responses
- 🌍 Hindi / multilingual voice support
- ☁️ Cloud deployment

## 🎓 Learning Objectives

This project demonstrates practical integration of:

- Retrieval-Augmented Generation
- Vector databases
- Embeddings
- Semantic search
- Local LLM inference
- Speech recognition
- Text-to-speech
- Conversational AI
- Python-based AI application development

## 📌 Project Status

**Status: 🟢 Working Prototype**

The current version successfully demonstrates the complete pipeline:

```
🎤 Voice Input
      ↓
📝 Speech-to-Text
      ↓
🔎 RAG Retrieval
      ↓
🧠 Mistral
      ↓
💬 Generated Response
      ↓
🔊 Voice Output
```

## 👨‍💻 Author

**Ashutosh Neekhra**
B.Tech — Computer Science Engineering (AI & ML)
Email: neekhraashutosh@gmail.com

## 📄 Purpose

This project was developed as an educational and practical demonstration of building a voice-enabled Retrieval-Augmented Generation system. It combines speech recognition, vector search, knowledge retrieval, local LLM inference, conversational memory, and text-to-speech into a single AI assistant.
