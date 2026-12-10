import anthropic;

client = anthropic.Anthropic()

message =client.messages.create(
    model="claude-3.0",
    max_tokens=1000,
    message=[
        {
            "role": "user",
            "content": "Write a short story about a robot learning to love."
        }
    ],
)

for block in message:
    if(block.type == "text"):
        print(block.text)
