# backend/rag_pipeline.py
import os
from dotenv import load_dotenv
from .api_handlers import APIRetriever

load_dotenv()

class RAGAgent:
    def __init__(self):
        self.retriever = APIRetriever()
        # if you later configure a real LLM, set keys in .env and implement granite_generate
        self.granite_key = os.getenv("GRANITE_API_KEY")
        self.granite_url = os.getenv("GRANITE_URL")

    def build_prompt(self, user_query: str, region: str = None, docs: list = None):
        context = ""
        if region:
            context += f"Region: {region}\n"
        if docs:
            for i, d in enumerate(docs, start=1):
                context += f"Context {i}: {d}\n"
        prompt = (
            "You are an expert agricultural advisor. Use the context below and answer user queries "
            "clearly and concisely suited for a small-scale farmer.\n\n"
            f"{context}\n"
            f"User Query: {user_query}\n\nAnswer:"
        )
        return prompt

    def granite_generate(self, prompt: str):
        """
        Placeholder for Granite/LLM. Returns a simple canned/mocked answer for testing.
        Replace this method with actual API/SDK call to IBM Granite or another model.
        """
        # Simple heuristics for demo
        q = prompt.lower()
        if "mandi rate" in q or "manda" in q or "price" in q or "tomato" in q:
            return "Sample mandi rate (mock): ₹26 per kg (Grade A)."
        if "rain" in q or "weather" in q:
            return "Mock weather: 10 mm expected tomorrow; avoid irrigation."
        if "pest" in q or "brown planthopper" in q:
            return "Mock pest advice: Use neem oil spray weekly; monitor fields every 3 days."
        if "crop" in q or "which crop" in q or "best crop" in q:
            return "Mock crop recommendation: Soybean or Red Gram (based on typical Kharif conditions)."
        # default
        return "Sorry — this is a demo response. Configure a real LLM (Granite) to get richer answers."

    def answer(self, user_query: str, region: str = None):
        # gather some context
        docs = []
        if region:
            try:
                w = self.retriever.get_weather(region)
                docs.append(f"Weather: {w}")
            except Exception:
                pass
            try:
                soil = self.retriever.get_soil_info(region)
                docs.append(f"Soil: {soil}")
            except Exception:
                pass
        # simple rate pull if tomato mentioned
        if "tomato" in user_query.lower():
            try:
                rate = self.retriever.get_mandi_rate("tomato", region)
                docs.append(f"Mandi rate for tomato: {rate}")
            except Exception:
                pass

        prompt = self.build_prompt(user_query, region=region, docs=docs)
        # use granite_generate placeholder for now
        return self.granite_generate(prompt)
