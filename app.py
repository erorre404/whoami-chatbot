from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

faq = {
    "hi": " Hello! Try asking me something! the questions should include the keywords: 'who is othman', 'skills', 'projects', 'interests', 'certifications', or 'how does it work'.",
    "who is othman": "Othman is a software engineering student passionate about AI and digital transformation.",
    "skills": "I have experience with Python, JavaScript, Java, C, C# , HTML, CSS, PHP, Algorithms,OOP, SQL, Linux , Windows.",
    "projects": "I built Smart Parking, Smart Agriculture, Helpdesk platform, and this Q&A chatbot.",
    "interests": "Artificial Intelligence & Machine Learning , Data Science & Data Analysis, Intelligent Systems & Automation, Cybersecurity Fundamentals.",
    "certifications": "1- AI Fluency: Framework & Foundations – Anthropic ,\n 2- AI Fluency for Students – Anthropic ,\n 3- Claude 101 – Anthropic , \n 4- Claude Code in Action – Anthropic , \n 5-  Introduction to Cybersecurity – Cisco Networking Academy",
    "how does it work": "The system receives your question and returns the best matching answer.",
}

def get_answer(question):
    question = question.lower()

    for key in faq:
        if key in question:
            return faq[key]

    return "I'm still learning. Try another question."

@app.route('/')
def home():
    return "Chatbot API is running"

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    question = data.get("question", "")

    answer = get_answer(question)

    return jsonify({"answer": answer})

if __name__ == '__main__':
    app.run(debug=True)