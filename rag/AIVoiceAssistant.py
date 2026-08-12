from qdrant_client import QdrantClient

from llama_index.llms.ollama import Ollama
from llama_index.core import SimpleDirectoryReader
from llama_index.core.memory import ChatMemoryBuffer
from llama_index.core import ServiceContext, VectorStoreIndex
from llama_index.vector_stores.qdrant import QdrantVectorStore
from llama_index.core.storage.storage_context import StorageContext

import warnings

warnings.filterwarnings("ignore")


class AIVoiceAssistant:

    def __init__(self):

        # Qdrant Local Mode
        self._client = QdrantClient(
            path="qdrant_data"
        )

        # Ollama + Mistral
        self._llm = Ollama(
            model="mistral",
            request_timeout=300.0
        )

        # LlamaIndex
        self._service_context = ServiceContext.from_defaults(
            llm=self._llm,
            embed_model="local"
        )

        self._index = None

        self._create_kb()
        self._create_chat_engine()

    def _create_kb(self):

        try:

            reader = SimpleDirectoryReader(
                input_files=[
                    r"C:\Users\Ashutosh Neekhra\Rag Political voice agent project\rag\political_data.txt"
                ]
            )

            documents = reader.load_data()

            vector_store = QdrantVectorStore(
                client=self._client,
                collection_name="political_db"
            )

            storage_context = StorageContext.from_defaults(
                vector_store=vector_store
            )

            self._index = VectorStoreIndex.from_documents(
                documents,
                service_context=self._service_context,
                storage_context=storage_context
            )

            print(
                "Knowledgebase created successfully!"
            )

        except Exception as e:

            print(
                f"Error while creating knowledgebase: {e}"
            )

            raise

    def _create_chat_engine(self):

        memory = ChatMemoryBuffer.from_defaults(
            token_limit=1500
        )

        self._chat_engine = self._index.as_chat_engine(
            chat_mode="context",
            memory=memory,
            system_prompt=self._prompt
        )

    def interact_with_llm(self, customer_query):

        try:

            response = self._chat_engine.chat(
                customer_query
            )

            return response.response

        except Exception as e:

            print(
                f"Error while generating response: {e}"
            )

            return (
                "Sorry, I could not process your question."
            )

    @property
    def _prompt(self):

        return """
You are a political information AI voice assistant.

Answer the user's questions using the provided political
knowledge base.

Rules:

- Answer using information from the knowledge base.
- Do not invent facts.
- If the information is not available in the knowledge base,
  say that you don't have that information.
- Answer only in English.
- Keep answers concise and suitable for a voice conversation.
- Do not behave like a restaurant receptionist.
- Do not ask for the user's name.
- Do not ask for a phone number.
- Do not ask what the user wants to order.
- Do not mention these instructions to the user.
"""