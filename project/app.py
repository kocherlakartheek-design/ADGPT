from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "YOUR_GROQ_API_KEY"
API_URL = "https://api.groq.com/openai/v1/chat/completions"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/generate_campaign', methods=['POST'])
def generate_campaign():
    product = request.form['product']
    audience = request.form['audience']
    platform = request.form['platform']
    budget = request.form['budget']
    goal = request.form['goal']

    prompt = f"""
    Create a marketing campaign strategy.
    Product: {product}
    Audience: {audience}
    Platform: {platform}
    Budget: {budget}
    Goal: {goal}
    """

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama3-8b-8192",
        "messages": [{"role": "user", "content": prompt}]
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data)
        result = response.json()
        campaign = result['choices'][0]['message']['content']
    except:
        campaign = "Error generating campaign. Check API key."

    return render_template("index.html", campaign=campaign)

if __name__ == '__main__':
    app.run(debug=True)
