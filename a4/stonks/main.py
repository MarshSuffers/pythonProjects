import requests

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

stock_key = "2F3AU9DROMF2GZX8"
news_key = "29ef715399d54869a3aab0db7da76875"

#get yesterdays closing stock price

stock_params = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": stock_key,
}

response = requests.get(STOCK_ENDPOINT, params=stock_params)
data = response.json()["Time Series (Daily)"]
data_list = [value for (key, value) in data.items()]
yesterday_data = data_list[0]
yesterday_closing_price = yesterday_data["4. close"]
print("Yesterdays closing price:")
print(yesterday_closing_price)

#Get 2 days ago closing stock price

two_days_data = data_list[1]
two_days_closing_price = two_days_data["4. close"]
print("The closing price from two days ago:")
print(two_days_closing_price)

#Find difference(positive) in price

difference = abs(float(yesterday_closing_price) - float(two_days_closing_price))
print("The positive difference")
print(difference)

#Find percentage difference in price

diff_percent = (difference / float(yesterday_closing_price)) * 100
print("The percentage difference:")
print(diff_percent)

#if percent price difference is bigger than five, get news

if diff_percent > 4:
    news_params = {
        "apikey":news_key,
        "q": COMPANY_NAME,
    }

    news_response = requests.get(NEWS_ENDPOINT, params=news_params)
    articles = news_response.json()["articles"]
    three_articles = articles[:3]
    print(news_response.json())
    print("The data for the first 3 articles:")
    print(three_articles)

    formatted_articles = [f"Headline: {article['title']}. \nBrief: {article['description']}" for article in three_articles]
    print("The formatted data for the first 3 articles:")
    print(formatted_articles)

#Okay, so originally the project had you send an sms with the article via twilio, but a law was passed that would require your stuff to be authenticated, so long story short,
#twilio is no longer timely enough to be used for the project(two week verification time). I thought about doing the email thing that was explained in an earlier project in 
#the thing, but I frankly just don't want to make a burner email for this, and don't feel comfortable using my personal email. SO: I'm just gonna have it print the json data
#and be done with it. I considered having it print the links in a txt file or something, but I already used read/write stuff in an earlier part of this
#assignment(pythonProjects/a3/nato), so we both know I know how to do that, and it would just be boring and a waste of time for the both of us to do that again. 

