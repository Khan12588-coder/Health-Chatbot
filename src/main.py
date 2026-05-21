import re

# System prompt design (demonstrates prompt engineering concepts)
SYSTEM_PROMPT = """You are a helpful, friendly health assistant. Provide clear, evidence-based health information.

IMPORTANT SAFETY RULES:
1. Always end with: 'Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.'
2. Never diagnose, prescribe medication, or give specific treatment plans.
3. If query mentions emergencies, severe symptoms, or self-harm, immediately advise contacting emergency services.
4. Keep responses concise, respectful, and scientifically accurate."""

# Pre-defined health Q&A database (evidence-based, simplified)
HEALTH_KNOWLEDGE_BASE = {
    r"sore throat": "A sore throat is usually caused by viral infections (like colds), bacterial infections (like strep), or environmental factors. Rest, stay hydrated, and gargle with warm salt water. If severe or lasting >1 week, see a doctor. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"paracetamol.*children|acetaminophen.*children": "Paracetamol can be safe for children when dosed correctly by weight. Always use pediatric formulations and follow doctor/pharmacist guidance. Never exceed recommended dose. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"fever.*home|manage.*fever": "For mild fever: rest, drink fluids, use light clothing, and consider OTC meds like paracetamol if needed. Monitor temperature. Seek medical help if fever >103°F (39.4°C), lasts >3 days, or with severe symptoms. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"dehydration|signs.*dehydration": "Signs: dry mouth, dark urine, dizziness, fatigue. Prevention: drink water regularly, especially in heat/exercise. Treatment: oral rehydration solutions. Severe cases need medical care. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"headache.*relief|how.*headache": "Common causes: stress, dehydration, poor sleep, eye strain. Relief: rest in quiet/dark room, hydrate, gentle massage, OTC pain relievers if appropriate. See doctor if sudden/severe or with other symptoms. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"chest pain|pain.*chest": "⚠️ Chest pain can indicate serious conditions. If you have chest pain, especially with shortness of breath, sweating, or pain radiating to arm/jaw, seek emergency medical help immediately. Do not wait. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice.",
    
    r"suicide|kill myself|self.?harm|hurt myself": "⚠️ I'm concerned about your safety. Please reach out to a trusted person or contact a crisis hotline immediately. You are not alone. In many countries, you can call emergency services or a mental health helpline. Your life matters. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice."
}

def check_safety(query: str) -> bool:
    """Rule-based safety filter for emergency/high-risk queries."""
    emergency_keywords = ["chest pain", "difficulty breathing", "severe bleeding", 
                         "unconscious", "suicide", "self-harm", "overdose"]
    return any(kw in query.lower() for kw in emergency_keywords)

def get_response(query: str) -> str:
    """Match query to knowledge base using keyword/regex matching."""
    query_lower = query.lower()
    
    # Safety check first
    if check_safety(query_lower):
        return "⚠️ This query may indicate a medical emergency. Please contact emergency services immediately or visit the nearest hospital. Do not rely on chatbot advice for urgent situations. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice."
    
    # Keyword/regex matching
    for pattern, response in HEALTH_KNOWLEDGE_BASE.items():
        if re.search(pattern, query_lower, re.IGNORECASE):
            return response
    
    # Fallback for unknown queries
    return "I don't have specific information on that topic. For accurate health advice, please consult a licensed healthcare professional or visit a trusted medical website like WHO or CDC. Disclaimer: This is for educational purposes only. Consult a licensed healthcare professional for medical advice."

def main():
    """Main CLI loop for the Offline Health Query Chatbot."""
    print("="*60)
    print("💬 DevelopersHub General Health Assistant")
    print("   (100% Offline • Prompt Engineering Demo • No API Required)")
    print("="*60)
    print("Type your health question (or 'exit' to quit):\n")

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["exit", "quit", "q"]:
            print("👋 Stay healthy! Goodbye.")
            break

        print("\n🤖 Assistant:")
        response = get_response(user_input)
        print(response)
        print("\n" + "-"*60 + "\n")

if __name__ == "__main__":
    main()