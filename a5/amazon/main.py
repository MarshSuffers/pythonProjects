
from bs4 import BeautifulSoup
import requests
import smtplib
import os
from dotenv import load_dotenv

# .env
load_dotenv()

# url
url = "https://www.amazon.com/dp/B075CYMYK6?psc=1&ref_=cm_sw_r_cp_ud_ct_FM9M699VKHTT47YD50Q6"

# add headers

header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.125 Safari/537.36",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8"
}

response = requests.get(url, headers=header, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.content, "html.parser")

# Main
price_element = soup.find(class_="a-offscreen")

if price_element is None:
    raise ValueError("Could not find the product price on Amazon.")

price = price_element.get_text(strip=True)

price_without_currency = price.split("$")[1]

price_as_float = float(price_without_currency)
print(price_as_float)

title_element = soup.find(id="productTitle")

if title_element is None:
    raise ValueError("Could not find the product title on Amazon.")

title = title_element.get_text().strip()
print(title)

BUY_PRICE = 70

if price_as_float < BUY_PRICE:
    message = f"{title} is on sale for {price}!"

    # Send Email

    with smtplib.SMTP(os.environ["SMTP_ADDRESS"], port=587) as connection:
        connection.starttls()

        connection.login(
            os.environ["EMAIL_ADDRESS"],
            os.environ["EMAIL_PASSWORD"]
        )

        connection.sendmail(
            from_addr=os.environ["EMAIL_ADDRESS"],
            to_addrs=os.environ["EMAIL_ADDRESS"],
            msg=f"Subject: Amazon Price Alert!\n\n{message}\n{url}".encode("utf-8")
        )

    print("Price alert email sent")
else:
    print(f"Current price ({price}) is above your target price (${BUY_PRICE}).")

