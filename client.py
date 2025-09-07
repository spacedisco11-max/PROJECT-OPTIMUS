from openai import OpenAI

client = OpenAI(api_key="YOUR_API_HERE")   

response = client.responses.create(
    model="gpt-4o-mini",
    store=True, 
    input=[
        {"role": "system", "content": "You are Jarvis, a helpful assistant."},
        {"role": "user", "content": "what is coding?"}
    ]
)

print(response.output_text)


# client = OpenAI(
#   api_key=

