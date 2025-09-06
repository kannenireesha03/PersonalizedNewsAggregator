from flask import Flask, render_template, request, jsonify
import requests
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

app = Flask(__name__)

NEWS_API_KEY = os.getenv('NEWS_API_KEY')  # Read API key from environment

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/get_news', methods=['POST'])
def get_news():
    data = request.get_json()
    interests = data.get('interests', '')

    if not interests:
        return jsonify({'status': 'error', 'message': 'No interests provided'}), 400

    query = ','.join(interests.split(','))
    url = f'https://newsapi.org/v2/everything?q={query}&sortBy=publishedAt&language=en&apiKey={NEWS_API_KEY}'
    response = requests.get(url)
    news = response.json()

    if news.get('status') == 'ok':
        articles = news.get('articles', [])[:10]
        return jsonify({'status': 'success', 'articles': articles})
    else:
        return jsonify({'status': 'error', 'message': 'Failed to fetch news'}), 500

if __name__ == '__main__':
    app.run(debug=True)
