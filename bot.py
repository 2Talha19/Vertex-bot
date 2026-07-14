import json
from datetime import datetime

class YourBot:
    def __init__(self, knowledge_file="knowledge.json"):
        self.knowledge_file = knowledge_file
        self.knowledge = self.load_knowledge()
        self.analytics = self.load_analytics()

    def load_knowledge(self):
        try:
            with open(self.knowledge_file, "r") as f:
                data = json.load(f)
                # Convert old format to new format
                for key, value in data.items():
                    if isinstance(value, str):
                        # Old format: just a string
                        data[key] = {
                            "answer": value,
                            "category": "General",
                            "created": datetime.now().isoformat()
                        }
                return data
        except:
            return {}

    def save_knowledge(self):
        with open(self.knowledge_file, "w") as f:
            json.dump(self.knowledge, f, indent=2)

    def load_analytics(self):
        try:
            with open("analytics.json", "r") as f:
                return json.load(f)
        except:
            return {"total_questions": 0, "questions": {}, "logs": []}

    def save_analytics(self):
        with open("analytics.json", "w") as f:
            json.dump(self.analytics, f, indent=2)

    def teach(self, question, answer, category="General"):
        self.knowledge[question.lower().strip()] = {
            "answer": answer,
            "category": category,
            "created": datetime.now().isoformat()
        }
        self.save_knowledge()
        return f"✅ Got it! I'll remember: '{question}' → '{answer}' (Category: {category})"

    def ask(self, question):
        q = question.lower().strip()

        self.track_question(q)

        if q in self.knowledge:
            data = self.knowledge[q]
            if isinstance(data, dict):
                return data.get("answer", "I don't have an answer for that.")
            else:
                return str(data)

        for known_q in self.knowledge:
            if any(word in q for word in known_q.split()):
                data = self.knowledge[known_q]
                if isinstance(data, dict):
                    answer = data.get("answer", "I don't have an answer for that.")
                else:
                    answer = str(data)
                return f"🤔 Did you mean? '{known_q}' → {answer}"

        return "🙈 I don't know that yet. Only the admin can teach me new things!"

    def track_question(self, question):
        """Track questions for analytics"""
        self.analytics["total_questions"] += 1
        if question in self.analytics["questions"]:
            self.analytics["questions"][question] += 1
        else:
            self.analytics["questions"][question] = 1

        self.analytics["logs"].append({
            "question": question,
            "timestamp": datetime.now().isoformat()
        })
        if len(self.analytics["logs"]) > 100:
            self.analytics["logs"] = self.analytics["logs"][-100:]

        self.save_analytics()

    def get_analytics(self):
        return self.analytics

    def get_popular_questions(self, limit=10):
        sorted_q = sorted(self.analytics["questions"].items(), key=lambda x: x[1], reverse=True)
        return sorted_q[:limit]

    def get_categories(self):
        categories = {}
        for q, data in self.knowledge.items():
            if isinstance(data, dict):
                cat = data.get("category", "General")
            else:
                cat = "General"
            categories[cat] = categories.get(cat, 0) + 1
        return categories

    def search_knowledge(self, query):
        results = {}
        q = query.lower().strip()
        for question, data in self.knowledge.items():
            if isinstance(data, dict):
                answer = data.get("answer", "")
                category = data.get("category", "General")
            else:
                answer = str(data)
                category = "General"

            if q in question or q in answer.lower():
                results[question] = {
                    "answer": answer,
                    "category": category,
                    "created": data.get("created", datetime.now().isoformat()) if isinstance(data, dict) else datetime.now().isoformat()
                }
        return results

    def export_knowledge(self):
        return self.knowledge

    def import_knowledge(self, data):
        count = 0
        for question, value in data.items():
            if isinstance(value, dict):
                self.knowledge[question] = value
            else:
                self.knowledge[question] = {
                    "answer": value,
                    "category": "General",
                    "created": datetime.now().isoformat()
                }
            count += 1
        self.save_knowledge()
        return count