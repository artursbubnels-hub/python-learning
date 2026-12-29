import json
text = '{"voltage": 11.4, "charging": true, "error": null}'
data = json.loads(text)
print(data ["voltage"] + 1)
print(data ["charging"])
print(data ["error"])