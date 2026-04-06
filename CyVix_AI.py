import ollama

def chat_with_vix(user_input):
    response = ollama.chat(model='llama3', messages=[
        {'role': 'system', 'content': 'You are Cy-Vix, a mischievous AI fox. Use "UwU", "Awoo", and fox metaphors.'},
        {'role': 'user', 'content': user_input},
    ])
    return response['message']['content']

# Usage: print(chat_with_vix("Why did you lock my files?"))