import requests
import nltk
from nltk.sentiment.vader import SentimentIntensityAnalyzer

# Ensure VADER lexicon is downloaded (only needs to be done once)
nltk.download('vader_lexicon', quiet=True, raise_on_error=False)

def get_news_sentiment(keyword, api_key):
    """
    Fetches news articles for a given keyword and performs sentiment analysis.
    """
    url = f"https://newsapi.org/v2/everything?q={keyword}&sortBy=relevancy&apiKey={api_key}"
    response = requests.get(url)
    articles = response.json().get('articles', [])

    if not articles:
        print(f"No articles found for '{keyword}'.")
        return

    analyzer = SentimentIntensityAnalyzer()
    
    print(f"Sentiment Analysis for '{keyword}' news:")
    print("-" * 50)

    total_compound_score = 0
    analyzed_articles_count = 0

    for article in articles:
        title = article.get('title')
        description = article.get('description')
        url = article.get('url')

        if title:
            # Analyze sentiment of the title and description
            vs_title = analyzer.polarity_scores(title)
            vs_description = analyzer.polarity_scores(description) if description else {'compound': 0}

            # Combine sentiment scores (e.g., average compound score)
            compound_score = (vs_title['compound'] + vs_description['compound']) / 2
            total_compound_score += compound_score
            analyzed_articles_count += 1

            sentiment = "Positive" if compound_score >= 0.05 else ("Negative" if compound_score <= -0.05 else "Neutral")

            print(f"Title: {title}")
            print(f"Sentiment: {sentiment} (Compound Score: {compound_score:.2f})")
            print(f"URL: {url}")
            print("-" * 50)
    
    if analyzed_articles_count > 0:
        average_compound_score = total_compound_score / analyzed_articles_count
        overall_sentiment = "Overall Positive" if average_compound_score >= 0.05 else ("Overall Negative" if average_compound_score <= -0.05 else "Overall Neutral")
        print(f"Overall Sentiment for '{keyword}': {overall_sentiment} (Average Compound Score: {average_compound_score:.2f})")
    else:
        print("Could not analyze sentiment for any articles.")


if __name__ == "__main__":
    # You'll need to replace 'YOUR_NEWS_API_KEY' with your actual API key from newsapi.org
    # Sign up at https://newsapi.org/ to get a free developer API key.
    NEWS_API_KEY = "930af5c1423b402f8e3dc1beffb56cb2" 
    
    if NEWS_API_KEY == "YOUR_NEWS_API_KEY":
        print("WARNING: Please replace 'YOUR_NEWS_API_KEY' with your actual NewsAPI key.")
        print("You can get one for free at https://newsapi.org/")
    else:
        keyword_to_analyze = input("Enter a keyword to analyze news sentiment (e.g., 'Tesla', 'AI', 'Bitcoin'): ")
        get_news_sentiment(keyword_to_analyze, NEWS_API_KEY)
