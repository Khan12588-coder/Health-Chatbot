# 💬 Task 4: General Health Query Chatbot (Prompt Engineering & Safety)

## 🎯 Objective
Create a chatbot that answers general health-related questions using prompt engineering and built-in safety filters, as specified in DevelopersHub AI/ML Internship Task 4.

## ✅ Internship Requirements Met
| Requirement | Implementation |
|-------------|----------------|
| Prompt engineering for friendly/clear responses | Structured system prompt with tone, format & medical disclaimer rules |
| Safety filters to avoid harmful advice | Keyword-based emergency detection + strict escalation messaging |
| Example queries from instructions | `"What causes a sore throat?"`, `"Is paracetamol safe for children?"` included in test suite |
| Simple conversational agent | CLI-based interactive loop with graceful exit & fallback responses |

## 🛠️ How to Run (Simple & Offline)
1. Ensure **Python 3.x** is installed (tested on Python 3.14).
2. Run the chatbot — **no installation or dependencies required**:
   ```bash
   python src/main.py