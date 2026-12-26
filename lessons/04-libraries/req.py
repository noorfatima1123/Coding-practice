#Use requests.get on https://itunes.apple.com/search?entity=song&limit=1&term=weezer and print the response text.

import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

response = requests.get(
    "https://itunes.apple.com/search?entity=song&limit=5&term=" + sys.argv[1]
)

print(json.dumps(response.json(), indent=2))

