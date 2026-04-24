import google.generativeai as genai
import json

# Add your Gemini API Key
genai.configure(api_key="YOUR_GEMINI_API_KEY")

# Load Gemini model
model = genai.GenerativeModel("gemini-1.5-flash")

# Input messages
messages = [
    "My payment got deducted but service is not activated",
    "App crashes every time I login",
    "How to change my email address?"
]

# Function to classify dynamically using AI
def classify_message(message):
    prompt = f"""
You are a support ticket classifier.

Classify the given message into:

Categories:
- Billing
- Technical Issue
- Account
- General Inquiry

Priority Levels:
- High
- Medium
- Low

Return ONLY valid JSON like this:

{{
    "category": "",
    "priority": ""
}}

Message:
"{message}"
"""

    response = model.generate_content(prompt)

    result = response.text.strip()

    # Remove markdown formatting if present
    result = result.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(result)
    except:
        return {
            "category": "Unknown",
            "priority": "Unknown"
        }

# Final output list
final_output = []

for msg in messages:
    classified = classify_message(msg)

    final_output.append({
        "message": msg,
        "category": classified["category"],
        "priority": classified["priority"]
    })

# Print final JSON output
print(json.dumps(final_output, indent=4))
