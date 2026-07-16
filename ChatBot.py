from datetime import datetime

import pandas as pd

import gspread


class ChatBot:
    def __init__(self):

        self.rules = {
                        "hello" : "Bot: Hi, How are you doing today!",
                        "hi" : "Bot: Hey there, How can I help you",
                        "help" : "Bot: How can I help you",
                      }

        self.fallback_response = "Bot: Sorry, i don't understand that"

        self.waiting_for_order_id = False

        try:
                self.df = pd.read_excel("D:\\Projects\\ChatBot\\ChatBot\\Dataset_for_Data_Analytics.xlsx")
        except Exception as e:
                print("Bot: Couldn't log order dataset, Exiting")
                print("Debug Error:", e)
    
                exit()

        gc = gspread.service_account(filename="credentials.json")
        sheet = gc.open("ChatBot-Project")
        self.worksheet = sheet.sheet1

    def get_response(self, user_input):
         words = user_input.split()
         for keyword, response in self.rules.items():
            if keyword in words:
                return response
         return self.fallback_response

    def get_order_status(self, order_id):

        result = self.df[self.df["OrderID"] == order_id.upper()]

        if len(result) == 0:
            return "Bot: Sorry, I couldn't find your order!"

        order_details = result.iloc[0].to_dict()

        details_text = "Bot: Here are your order details:\n"
        for key, value in order_details.items():
            details_text += f"  {key}: {value}\n"

        return details_text


    def log_conversation(self, user_msg, bot_msg):
            timestamp = datetime.now().strftime("%d-%m-%Y, %H:%M:%S")
            try:
               self.worksheet.append_row([timestamp, user_msg, bot_msg])
            except Exception as e:
               print("Bot: (Couldn't save to log our conversation, but continuning anyway!)")
               print("Debug Error: ", e)


    def run(self):

            print("Bot: Welcome To A Rule-Based AI ChatBot!")
            print("Bot: Type 'Bye' to exit")

            while True:
               self.user_input = input("You: ").strip()

               if self.waiting_for_order_id:
                  status = self.get_order_status(self.user_input)
                  print(status)

                  self.log_conversation(self.user_input, status)

                  self.waiting_for_order_id = False


               elif self.user_input.lower() == "bye":
                   bot_reply = ("Bot: Goodbye!")
                   print(bot_reply)

                   self.log_conversation(self.user_input, bot_reply)

                   break

               elif "order" in self.user_input.lower().split() or "status" in self.user_input.lower().split():
                   bot_reply = ("Bot: What's your Order ID: ")
                   print(bot_reply)

                   self.log_conversation(self.user_input, bot_reply)

                   self.waiting_for_order_id = True 

               else:
                   bot_reply = self.get_response(self.user_input.lower())
                   print(bot_reply)

                   self.log_conversation(self.user_input, bot_reply)


bot = ChatBot()
bot.run()