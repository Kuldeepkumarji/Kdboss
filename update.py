import requests

# आपका असली Firebase डेटाबेस लिंक
FIREBASE_URL = (
    "https://firebaseio.com"
)

# यहाँ उस वैध स्रोत (API या वेबसाइट) का लिंक डालना होगा जहाँ से डेटा लाना है
SOURCE_URL = "https://example.com"

try:
  # बाहरी स्रोत से डेटा लाना
  res = requests.get(SOURCE_URL, timeout=10)

  # आपकी वेबसाइट ठीक इसी फॉर्मेट को पढ़ती है:
  payload = {
      "markets": [
          {"name": "KALYAN MORNING", "result": "123-45-678"},
          {"name": "MILAN MORNING", "result": "456-78-901"},
      ]
  }

  # सीधे आपके Firebase पर डेटा भेजना
  r = requests.patch(FIREBASE_URL, json=payload)
  print("Status:", r.status_code)

except Exception as e:
  print("Error:", e)
