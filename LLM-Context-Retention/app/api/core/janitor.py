import os
import uuid
import ollama
from datetime import datetime
from dotenv import load_dotenv
from neo4j import GraphDatabase
from pinecone import Pinecone

load_dotenv()


class ColdPathJanitor:
    def __init__(self):
        # DB Connections
        self.neo4j_driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
        )
        self.pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
        self.index = self.pc.Index(os.getenv("PINECONE_INDEX_NAME"))
        self.embedding_model = os.getenv("OLLAMA_MODEL", "nomic-embed-text")

    def _get_embeddings(self, text):
        """Generates embeddings using Ollama."""
        response = ollama.embeddings(model=self.embedding_model, prompt=text)
        return response["embedding"]

    def store_memory(self, content, date_string):
        """
        The Core Process:
        1. Generate Embedding
        2. Assign Unique Event ID
        3. Upsert to Pinecone (Vector)
        4. Link to Timeline in Neo4j (Graph)
        """
        event_id = f"evt_{uuid.uuid4().hex[:8]}"

        # 1 & 2: Prepare Vector Data
        vector = self._get_embeddings(content)

        # 3. Save to Pinecone
        self.index.upsert(
            vectors=[{
                "id": event_id,
                "values": vector,
                "metadata": {
                    "text": content,
                    "event_id": event_id,
                    "date": date_string
                }
            }]
        )

        # 4. Save to Neo4j & Chain to Previous Memory
        # Find the latest 'Event' and link the new one to it to form a timeline.
        query = """
        MERGE (g:Genesis {id: "root"})
        WITH g
        OPTIONAL MATCH (last:Event)
        WHERE NOT (last)-[:NEXT]->()
        CREATE (e:Event {id: $id, text: $text, date: date($date)})
        WITH g, e, last
        FOREACH (_ IN CASE WHEN last IS NULL THEN [1] ELSE [] END | MERGE (g)-[:NEXT]->(e))
        FOREACH (_ IN CASE WHEN last IS NOT NULL THEN [1] ELSE [] END | MERGE (last)-[:NEXT]->(e))
        RETURN e.id as saved_id
        """

        with self.neo4j_driver.session() as session:
            session.run(query, id=event_id, text=content, date=date_string)

        return f"Memory archived with ID: {event_id}"

    def close(self):
        self.neo4j_driver.close()
