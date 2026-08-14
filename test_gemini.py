from llm.gemini_client import GeminiClient


print()
print("=" * 60)
print("GEMINI + LANGCHAIN TEST")
print("=" * 60)
print()

client = GeminiClient()

response = client.invoke(
    "Explain the Software Development Life Cycle in one sentence."
)

print(response)

print()
print("=" * 60)
print("GEMINI TEST PASSED")
print("=" * 60)