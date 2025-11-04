import colorama
from colorama import Fore, Style
import datetime

colorama.init()

def get_response(user_input, memory):
    user_input = user_input.lower()
    if "hello" in user_input or "hi" in user_input:
        return f"Hi {memory.get('name', '')}! How can I assist you?", memory
    elif "how are you" in user_input:
        return "I'm doing great! How can I help you today?", memory
    elif "your name" in user_input:
        return "I'm Chatbot, your virtual assistant.", memory
    elif "bye" in user_input:
        return "Goodbye! Have a wonderful day!", memory
    elif "weather" in user_input:
        return "I'm not connected to the internet, so I can't get real weather info right now!", memory
    elif "date" in user_input or "time" in user_input:
        now = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
        return f"It's currently {now}.", memory
    elif "joke" in user_input:
        return "Why did the python go to school? Because it wanted to improve its 'class'!", memory
    elif "help" in user_input:
        return "You can say hello, ask for my name, check the date/time, or ask for a joke!", memory
    elif "thank" in user_input:
        return "You're very welcome!", memory
    elif "my name is" in user_input:
        name = user_input.split("my name is")[-1].strip().capitalize()
        memory["name"] = name
        return f"Nice to meet you, {name}!", memory
    else:
        return "I'm not sure how to respond to that. Try asking for the time, a joke, or say hi!", memory

def log_message(message):
    with open('chatbot_log.txt', 'a') as f:
        f.write(f"{message}\n")

def chatbot():
    print(Fore.CYAN + "Hello! I'm Chatbot. Type 'exit' at any time to end the chat." + Style.RESET_ALL)
    memory = {}
    while True:
        user_input_raw = input(Fore.YELLOW + "You: " + Style.RESET_ALL)
        user_input = user_input_raw.lower().strip()
        timestamp = datetime.datetime.now().strftime("[%H:%M]")
        if "exit" in user_input:
            print(Fore.CYAN + f"{timestamp} Chatbot: Goodbye! Have a great day!" + Style.RESET_ALL)
            log_message(f"{timestamp} You: {user_input_raw}")
            log_message(f"{timestamp} Chatbot: Goodbye! Have a great day!")
            break
        response, memory = get_response(user_input, memory)
        print(Fore.CYAN + f"{timestamp} Chatbot: {response}" + Style.RESET_ALL)
        log_message(f"{timestamp} You: {user_input_raw}")
        log_message(f"{timestamp} Chatbot: {response}")

if __name__ == "__main__":
    chatbot()