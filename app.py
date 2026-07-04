from flask import Flask, render_template, request, redirect
from google import genai
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Store chat history (temporary)
chat_history = []

# Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":

        message = request.form["user_input"]

        # Load products
        with open("products.json", "r") as file:
            products = json.load(file)

        # Smart Product Search
        filtered_products = []

        for product in products:
            if (
                product["material"].lower() in message.lower()
                or product["name"].lower() in message.lower()
            ):
                filtered_products.append(product)

        # If nothing matched, send all products
        if not filtered_products:
            filtered_products = products

        prompt = f"""
You are SR AI Assistant.

Rules:
- You only answer questions related to SR Dinner Sets.
- Use only the product information provided.
- If the question is unrelated (mobile, cricket, politics, coding, etc.), reply:
  "Sorry, I can only help with SR Dinner Sets products."
- Keep answers short and friendly.

Products:
{filtered_products}

Customer Question:
{message}
"""

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            reply = response.text

        except Exception:
            reply = "⚠️ Sorry, the AI service is temporarily unavailable."

        chat_history.append({
            "question": message,
            "answer": reply
        })

    return render_template(
        "index.html",
        history=chat_history
    )


@app.route("/clear")
def clear():
    chat_history.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)