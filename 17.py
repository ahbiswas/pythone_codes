def basic_chatbot():
    print("Basic Chatbot: Hello! I'm a simple chatbot. Type 'bye' to exit.")
    print("You can ask for help, say hello, or just chat!")
    print("-" * 50)
    while True:
        user_message = input("You: ").lower().strip()
        if user_message == 'bye' or user_message == 'exit' or user_message == 'quit':
            print("Chatbot: Goodbye! Have a great day!")
            break
        if not user_message:
            print("Chatbot: I didn't hear anything. Can you type something?")
            continue
        if any(word in user_message for word in ['hello', 'hi', 'hey', 'hola']):
            print("Chatbot: Hello there! How can I help you today?")
        
        elif any(word in user_message for word in ['help', 'support', 'assist']):
            print("Chatbot: I can help you with basic conversations!")
            print("Chatbot: Try saying: hello, thanks, bye, or ask how I am.")
        
        elif any(word in user_message for word in ['thank', 'thanks', 'thank you']):
            print("Chatbot: You're welcome! Is there anything else I can help with?")
        
        elif any(word in user_message for word in ['how are you', 'how do you do']):
            print("Chatbot:  How are you?")
        
        elif any(word in user_message for word in ['name', 'who are you']):
            print("Chatbot: I'm Basic Bot, your friendly neighborhood chatbot!")
        
        elif any(word in user_message for word in ['time', 'what time']):
            from datetime import datetime
            current_time = datetime.now().strftime("%H:%M")
            print(f"Chatbot: The current time is {current_time}")
        
        elif any(word in user_message for word in ['date', 'today']):
            from datetime import datetime
            current_date = datetime.now().strftime("%B, %d, %Y")
            print(f"Chatbot: Today's date is {current_date}")
        
        elif any(word in user_message for word in ['joke', 'funny']):
            print("Chatbot: Why don't scientists trust atoms?")
            print("Chatbot: Because they make up everything! ")
        
        elif any(word in user_message for word in ['weather', 'temperature']):
            print("Chatbot: I wish I could check the weather, but I'm just a basic chatbot!")
            print("Chatbot: You might want to check a weather app for that.")
        
        elif any(word in user_message for word in ['sorry', 'apologize']):
            print("Chatbot: No need to apologize! We're just having a conversation.")
        
        elif any(word in user_message for word in ['yes', 'yeah', 'yep']):
            print("Chatbot: Great! What would you like to know?")
        
        elif any(word in user_message for word in ['no', 'nope', 'nah']):
            print("Chatbot: Okay, no problem! Let me know if you change your mind.")
        
        elif any(word in user_message for word in ['love', 'like']):
            print("Chatbot: Aww, that's sweet! I like chatting with you too!")
        
        elif '?' in user_message:
            print("Chatbot: That's an interesting question!")
            print("Chatbot: As a basic chatbot, I might not have all the answers, but I'll try my best!")
        
        else:
            print("Chatbot: I'm not sure I understand. Can you try rephrasing?")
            print("Chatbot: You can say: hello, help, thanks, or ask me how I am!")
if __name__=="__main__":
    basic_chatbot()