from ollama import chat

stream = chat(
    model="qwen3.5:4b",
    messages=[{'role': 'user', 'content': 'Explain a bubble sort algorithm in simple terms.'}],
    stream=True
)

in_thinking = False
content = ''
thinking = ''
for chunk in stream:
    if chunk.message.thinking:
        if not in_thinking:
            in_thinking = True
            print('Thinking:\n', end='', flush=True)
        print(chunk.message.thinking, end='', flush=True)
        # accumulate the partial thinking content
        thinking += chunk.message.thinking
    elif chunk.message.content:
        if in_thinking:
            in_thinking = False
            print('\n\nAnswer:\n', end='', flush=True)
        print(chunk.message.content, end='', flush=True)
        # accumulate the partitial content
        content += chunk.message.content

# append the accumulate field to the messages for the next request
new_message = [{'role': 'assistant', 'content': content, 'thinking': thinking}]