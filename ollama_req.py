import requests
import time

url="http://localhost:11434/api/generate"
json_data={"model": "llama3.2:1b", "prompt": "Why is the sky blue?", "stream": False}
start=time.time()
response=requests.post(url,json=json_data)
response_text=response.json()
print(response_text["response"])
print(f"Total time: {time.time() - start:.2f}s")
print(f"Tokens generated: {response_text['eval_count']}")
print(f"Tokens/sec: {response_text['eval_count'] / (response_text['eval_duration'] / 1e9):.1f}")