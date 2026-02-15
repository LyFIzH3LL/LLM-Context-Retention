import os
import ollama
from dotenv import load_dotenv
from neo4j import GraphDatabase

load_dotenv()


class MemoryOptimizer:
    def __init__(self):
        self.neo4j_driver = GraphDatabase.driver(
            os.getenv("NEO4J_URI"),
            auth=(os.getenv("NEO4J_USERNAME"), os.getenv("NEO4J_PASSWORD"))
        )
        self.model = os.getenv("CEO_MODEL", "llama3:8b")

    def run_consolidation(self, batch_size=5):
        """
        Scans the graph for the last 'X' events that haven't been summarized 
        and collapses them into a 'ConsolidatedInsight' node.
        """
        # 1. Fetch un-summarized events from Neo4j
        fetch_query = """
        MATCH (e:Event)
        WHERE NOT (e)-[:PART_OF]->(:Insight)
        RETURN e.text AS text, e.id AS id
        ORDER BY e.date DESC
        LIMIT $limit
        """

        with self.neo4j_driver.session() as session:
            result = session.run(fetch_query, limit=batch_size)
            events = [record for record in result]

        if len(events) < 2:
            return "Not enough new memories to consolidate."

        # 2. Use Llama-3 to summarize the cluster
        full_text = " ".join([e["text"] for e in events])
        summary_prompt = f"Summarize these related memories into a single concise insight: {full_text}"

        response = ollama.chat(
            model=self.model,
            messages=[{'role': 'user', 'content': summary_prompt}]
        )
        insight_text = response['message']['content']

        # 3. Create the Insight node and link old events to it
        # This "prunes" the graph by moving detail into a higher layer
        event_ids = [e["id"] for e in events]
        update_query = """
        CREATE (i:Insight {text: $insight_text, timestamp: datetime()})
        WITH i
        MATCH (e:Event) WHERE e.id IN $event_ids
        MERGE (e)-[:PART_OF]->(i)
        RETURN i.text as finalized_insight
        """

        with self.neo4j_driver.session() as session:
            session.run(update_query, insight_text=insight_text,
                        event_ids=event_ids)

        return f"Consolidated {len(events)} memories into 1 Insight."

    def close(self):
        self.neo4j_driver.close()
