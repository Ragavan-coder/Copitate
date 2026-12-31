# # # # from datetime import datetime, timedelta 
# # # # current = datetime.now() 
# # # # print(current)
# # # # print("Year:", current.year) 
# # # # print("Month:", current.month) 
# # # # print("Day:", current.day)

# # # # purc_date = current.date();
# # # # expire_date = purc_date+timedelta(days=10);

# # # import requests

# # # url = "https://jsonplaceholder.typicode.com/users"

# # # response = requests.get(url)

# # # data = response.json()

# # # print(data)

# # import requests
# # import pandas as pd

# # url = "https://jsonplaceholder.typicode.com/users"

# # response = requests.get(url)

# # data = response.json()

# # df = pd.DataFrame(data)
# # df1 = df.to_csv('users.csv', index=False)
# # print(df)
# import logging
# logging.basicConfig(
#     filename="database.log",
#     level=logging.INFO,
#     format="%(asctime)s-%(levelname)s-%(message)s"
# )
# logging.warning("Payment failed")
# logging.info("Order placed successfully")
# logging.error("Database connection failed")
# # import logging

# # # 1. Create logger
# # logger = logging.getLogger("StudentApp")
# # logger.setLevel(logging.DEBUG)

# # # 2. Create FileHandler
# # handler = logging.FileHandler("student.log")

# # # 3. Create Formatter
# # formatter = logging.Formatter(
# #     "%(asctime)s - %(levelname)s - %(message)s"
# # )

# # # 4. Connect formatter to handler
# # handler.setFormatter(formatter)

# # # 5. Connect handler to logger
# # logger.addHandler(handler)

# # # 6. Generate log messages
# # logger.info("Student application started")
# # logger.debug("Loading student details")
# # logger.warning("Student mark is missing")
# # logger.error("Database connection failed")
# # logger.critical("Student application crashed")


# # import os

# # amount = 500
# # if amount > 100:
# #     print("High amount")
# # try:
# #     with open("sales.csv", "r") as file:
# #         data = file.read()
# #         print("Sales file loaded successfully")
# #         print(data)

# # except FileNotFoundError:
# #     print("ERROR: sales.csv has not arrived yet!")
# # price = 500
# # quantity = 10
# # wrong_revenue = price + quantity
# # print("Wrong Revenue:", wrong_revenue)
# # correct_revenue = price * quantity
# # print("Correct Revenue:", correct_revenue)



# # def parse(rows):
# #     good = []
# #     bad = []

# #     for row in rows:
# #         try:
# #             good.append(float(row["amount"]))

# #         except (KeyError, ValueError, TypeError) as exc:
# #             bad.append((row, repr(exc)))

# # #     return good, bad
# # # rows = [
# # #     {"order_id": 101, "amount": "500"},
# # #     {"order_id": 102, "amount": "1000"},
# # #     {"order_id": 103, "amount": "N/A"},
# # #     {"order_id": 104, "amount": None},
# # #     {"order_id": 105, "price": "200"},
# # #     {"order_id": 106, "amount": "750"}
# # # ]

# # # good, bad = parse(rows)

# # # print("Good Records:", good)
# # # print("Bad Records:", bad)
# # # print("Total Good Records:", len(good))
# # # print("Total Bad Records:", len(bad))

# # ev5 = lambda n: "Even" if n % 2 == 0 else "Odd"

# # print(ev5(10))  
# # print(ev5(7)) 

# # Students = [
# #     {"name": "John", "marks": 80},
# #     {"name": "Alice", "marks": 72},
# #     {"name": "Bob", "marks": 59}
# # ]

# # result = sorted(Students, key=lambda x: x["marks"])

# # for student in result:
# #     print(student["name"])

# # import sys
# # sys.stdout.reconfigure(encoding='utf-8')
# def login_required(func):
#     def wrapper():
#         l1 = True
#         if l1:
#             return func()
#         else:
#             print("Please login first")
#     return wrapper
# @login_required
# def check_balance():
#     print("Your balance is ₹10,000")
# @login_required
# def deposit():
#     print("Deposit successful")
# @login_required
# def withdraw():
#     print("Withdrawal successful")
# @login_required
# def transfer():
#     print("Money transferred successfully")
# @login_required
# def transaction_history():
#     print("Displaying transaction history")
# check_balance()
# deposit()
# withdraw()
# transfer()
# transaction_history()
from textblob import TextBlob

text = input("Enter customer review: ")

analysis = TextBlob(text)

polarity = analysis.sentiment.polarity

if polarity > 0:
    print("Positive Review")

elif polarity < 0:
    print("Negative Review")

else:
    print("Neutral Review")

print("Polarity:", polarity)