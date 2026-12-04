import os
import smtplib
import ssl
from email.message import EmailMessage

import pandas as pd
import datetime as dt
from random import *




letters = ["letter_templates/letter_1.txt", "letter_templates/letter_2.txt", "letter_templates/letter_3.txt"]
MY_EMAIL = os.environ.get("MY_EMAIL")
MY_PASSWORD = os.environ.get("MY_PASSWORD")



#################### Extra Hard Starting Project ######################

# 1. Update the birthdays.csv

# 2. Check if today matches a birthday in the birthdays.csv
with open("birthdays.csv") as file:
    data = pd.read_csv("birthdays.csv")
    current_month = dt.datetime.now().month
    current_date = dt.datetime.now().day


    for rows in range(len(data)):
        birthday_month = data["month"][rows]
        birthday_date = data["day"][rows]
        name = data["name"][rows]
        if  birthday_date == current_date and birthday_month == current_month:
            random_letter = choice(letters)
            with open(random_letter, "r") as letter:
                contents = letter.read()
                updated_contents = contents.replace("[NAME]", name)
            try:
                with smtplib.SMTP("smtp.gmail.com", 587, timeout=15) as connection:
                    connection.ehlo()
                    connection.starttls(context=ssl.create_default_context())
                    connection.ehlo()
                    connection.login(my_email, password)
                    connection.sendmail(from_addr=my_email,msg=updated_contents,to_addrs=data["email"][rows])

                    print("Email sent successfully!")

            except smtplib.SMTPAuthenticationError:
                print("Authentication failed. Check your Gmail App Password.")

            except (TimeoutError, OSError) as error:
                print(f"Network connection error: {error}")

            except smtplib.SMTPException as error:
                print(f"SMTP error: {error}")




# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv


# 4. Send the letter generated in step 3 to that person's email address.




