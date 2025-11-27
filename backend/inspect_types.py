from google.genai import types

print("Types attributes:")
print([t for t in dir(types) if "File" in t or "Search" in t or "Store" in t or "Retriev" in t])
