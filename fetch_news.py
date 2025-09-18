import requests
import os
from dotenv import load_dotenv

load_dotenv("./userinfo.env")
api_key = os.getenv("NEWS_API_KEY")

def daily_news():
    url = "https://newsapi.org/v2/top-headlines"
    
    params = {
        'category' :'general',
        'language' : 'en',
        'apiKey' : api_key
    }

    response = requests.get(url, params=params)
    articles = response.json().get('articles', [])

    news_info = ""
    for article in articles[:10]:
        news_info += f"Title: {article['title']}\n"
        news_info += f"Link: {article['url']}\n"
        news_info += "-"*40 + "\n"
    return news_info
    