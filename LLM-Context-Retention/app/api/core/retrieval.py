import os
import ollama
from dotenv import load_dotenv
from neo4j import GraphDatabase
from pinecone import Pinecone

load_dotenv()


class HotPathRetriever:
    def __init__(self):
        self.neo4j_driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
        )
        self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index = self.pc.Index(os.getenv("PINECONE_INDEX_NAME"))
        self.embedding_model = os.getenv("OLLAMA_MODEL", "nomic-embed-text")

    def _get_embeddings(self, text):
        """Generates embeddings using modern Ollama embed API."""
        response = ollama.embed(model=self.embedding_model, input=text)
        return response["embeddings"][0]

    def _get_graph_pruning_ids(self, expanded_date):
        """Find Event IDs in Neo4j. Returns [] if date is None or no matches."""
        if not expanded_date:
            return []

        query = """
        MATCH (e:Event)
        WHERE e.date = $date
        RETURN e.id AS event_id
        """
        with self.neo4j_driver.session() as session:
            result = session.run(query, date=expanded_date)
            return [record["event_id"] for record in result]

    def retrieve(self, user_query, expanded_date=None):
        """
        Hybrid Retrieval: 
        1. Try to prune with Neo4j if a date is provided.
        2. Fallback to global vector search if no date or no graph matches.
        """
        # A. Find date-specific IDs
        valid_ids = self._get_graph_pruning_ids(expanded_date)

        # B. Prepare query vector
        query_vector = self._get_embeddings(user_query)

        # C. Define Pinecone Filter
        # If we have valid_ids, we strictly filter. Otherwise, search everything.
        search_filter = {"event_id": {"$in": valid_ids}} if valid_ids else None

        # D. Execute Query
        search_results = self.index.query(
            vector=query_vector,
            top_k=3,
            include_metadata=True,
            filter=search_filter
        )

        # E. Process Results
        if not search_results['matches']:
            return None  # Letting main.py handle the fallback to LLM's brain

        context_chunks = [match['metadata']['text']
                          for match in search_results['matches']]
        return "\n".join(context_chunks)

    def close(self):
        self.neo4j_driver.close()
