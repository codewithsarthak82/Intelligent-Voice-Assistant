from openai import OpenAI

# Initialize OpenAI client with API key
client = OpenAI(
    api_key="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"
)

# Create a chat completion request
completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "system", "content": "You are a virtual assistant named Jarvis, skilled in general knowledge about anything.You know all languages available."},
        {"role": "user", "content": "What is machine learning?"}
    ]
)

# Print the assistant's response
print(completion.choices[0].message.content)

