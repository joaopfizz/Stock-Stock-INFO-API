# News Sentiment Analyzer

This is a simple Python script that fetches recent news articles for a given keyword using the NewsAPI and then performs sentiment analysis on the article titles and descriptions using NLTK's VADER (Valence Aware Dictionary and sEntiment Reasoner) lexicon.

## Features

*   Fetches news articles from NewsAPI.
*   Performs sentiment analysis on news titles and descriptions.
*   Outputs individual article sentiments (Positive, Negative, Neutral) and their compound scores.
*   Provides an overall sentiment summary for the given keyword.

## Setup and Installation

To get this project up and running, follow these steps:

1.  **Clone the repository (or create the files manually if you received them that way):**

    ```bash
    git clone <repository_url> # If applicable
    cd NewsSentimentAnalyzer
    ```

2.  **Install Dependencies:**
    This project requires the `requests` and `nltk` libraries. You can install them using pip:

    ```bash
    pip install -r requirements.txt
    ```

3.  **Download NLTK VADER Lexicon:**
    The NLTK VADER sentiment analyzer requires a specific lexicon. You can download it by running a Python command:

    ```bash
    python -c "import nltk; nltk.download('vader_lexicon')"
    ```

4.  **Obtain a NewsAPI Key:**
    *   Go to [NewsAPI.org](https://newsapi.org/) and sign up for a free developer API key.
    *   Once you have your key, open the `main.py` file in the `NewsSentimentAnalyzer` directory.
    *   Locate the line `NEWS_API_KEY = "YOUR_NEWS_API_KEY"` and replace `"YOUR_NEWS_API_KEY"` with your actual API key.

## Usage

To run the script, navigate to the `NewsSentimentAnalyzer` directory in your terminal and execute:

```bash
python main.py
```

The script will prompt you to "Enter a keyword to analyze news sentiment (e.g., 'Tesla', 'AI', 'Bitcoin'):". Enter your desired keyword, and the script will fetch news articles and display their sentiment analysis.

## Example Output

```
Sentiment Analysis for 'Tesla' news:
--------------------------------------------------
Title: Tesla cuts prices for Model 3, Model Y in China - Reuters
Sentiment: Negative (Compound Score: -0.29)
URL: https://www.reuters.com/business/autos-transport/tesla-cuts-prices-model-3-model-y-china-reuters-2023-10-27/
--------------------------------------------------
Title: Tesla Model 3 'Project Highland' Refresh: What We Know - MotorTrend
Sentiment: Neutral (Compound Score: 0.00)
URL: https://www.motortrend.com/news/tesla-model-3-project-highland-refresh-update-details-info/
--------------------------------------------------
Overall Sentiment for 'Tesla': Overall Negative (Average Compound Score: -0.15)
```

