# src/agents/multi_agent_controller.py
import os
import pickle
from src.agents.clinic_agent import ClinicAgent
from src.agents.school_agent import SchoolAgent
from src.agents.procurement_agent import ProcurementAgent
from src.utils.logger import log

class MultiAgentController:
    def __init__(self):
        self.agents = {}

        # Load clinic index
        clinic_index_path = "data/index/clinic_index.pkl"
        if os.path.exists(clinic_index_path):
            with open(clinic_index_path, "rb") as f:
                clinic_data = pickle.load(f)
            self.agents["clinic"] = ClinicAgent(clinic_data["records"])
            log("✅ ClinicAgent initialized")
        else:
            log(f"❌ Clinic index not found at {clinic_index_path}")

        # Load school index
        school_index_path = "data/index/school_index.pkl"
        if os.path.exists(school_index_path):
            with open(school_index_path, "rb") as f:
                school_data = pickle.load(f)
            self.agents["school"] = SchoolAgent(school_data["records"])
            log("✅ SchoolAgent initialized")
        else:
            log(f"❌ School index not found at {school_index_path}")

        # Load procurement index
        procurement_index_path = "data/index/procurement_index.pkl"
        if os.path.exists(procurement_index_path):
            with open(procurement_index_path, "rb") as f:
                procurement_data = pickle.load(f)
            self.agents["procurement"] = ProcurementAgent(procurement_data["records"])
            log("✅ ProcurementAgent initialized")
        else:
            log(f"❌ Procurement index not found at {procurement_index_path}")

    def query(self, domain: str, query_text: str = None, top_k=3):
        domain = domain.lower()
        if domain not in self.agents:
            log(f"[⚠️] No agent available for domain '{domain}'")
            return [], None

        agent = self.agents[domain]

        # If query_text is empty or matches the domain, return all records
        if not query_text or query_text.strip().lower() == domain:
            results = agent.get_all_records()
            evidence_file = None
            return results, evidence_file

        # Normal query
        results, evidence_file = agent.answer_with_evidence(query_text, top_k=top_k)
        return results, evidence_file




