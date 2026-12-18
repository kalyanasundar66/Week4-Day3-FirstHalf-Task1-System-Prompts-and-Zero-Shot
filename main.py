
import os
import json
import re
import csv
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Project paths
BASE_DIR = Path(__file__).resolve().parent

PROMPTS_DIR = BASE_DIR / "prompts"
TICKETS_FILE = BASE_DIR / "tickets.json"
RESULTS_DIR = BASE_DIR / "results"

CATEGORIES = ["Billing", "Technical", "Account", "Shipping", "Refund", "Other"]
PRIORITIES = ["Low", "Medium", "High", "Urgent"]

PROMPT_VERSIONS = ["v1", "v2", "v3"]


# Load customer support tickets
def load_tickets():
    with open(TICKETS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


# Read the selected system prompt
def load_prompt(version):
    prompt_file = PROMPTS_DIR / f"{version}.txt"

    with open(prompt_file, "r", encoding="utf-8") as file:
        return file.read()


# Send ticket to Gemini for classification
def classify_ticket(client, model, prompt, ticket):
    response = client.models.generate_content(
        model=model,
        contents=f"Customer ticket:\n{ticket}",
        config=types.GenerateContentConfig(
            system_instruction=prompt,
            temperature=0
        )
    )

    return response.text or ""


# Extract category and priority from model response
def get_prediction(response):
    response = response.strip()

    # Try reading the response as JSON
    try:
        start = response.find("{")
        end = response.rfind("}")

        if start != -1 and end != -1:
            result = json.loads(response[start:end + 1])

            category = str(result.get("category", "")).strip().title()
            priority = str(result.get("priority", "")).strip().title()

            if category in CATEGORIES and priority in PRIORITIES:
                return category, priority

    except (json.JSONDecodeError, AttributeError, TypeError):
        pass

    # Handle normal text responses
    category = "Unparsed"
    priority = "Unparsed"

    for item in CATEGORIES:
        if re.search(rf"\b{item}\b", response, re.IGNORECASE):
            category = item
            break

    for item in PRIORITIES:
        if re.search(rf"\b{item}\b", response, re.IGNORECASE):
            priority = item
            break

    return category, priority


# Run classification for one prompt version
def evaluate_prompt(client, model, version, tickets):
    prompt = load_prompt(version)
    results = []

    print("\n" + "=" * 55)
    print(f"Testing {version.upper()}")
    print("=" * 55)

    for ticket in tickets:

        answer = classify_ticket(
            client,
            model,
            prompt,
            ticket["text"]
        )

        # Wait before sending the next API request
        time.sleep(5)

        predicted_category, predicted_priority = get_prediction(answer)

        expected_category = ticket["expected_category"]
        expected_priority = ticket["expected_priority"]

        correct = (
            predicted_category == expected_category
            and predicted_priority == expected_priority
        )

        result = {
            "version": version,
            "ticket_id": ticket["id"],
            "predicted_category": predicted_category,
            "predicted_priority": predicted_priority,
            "expected_category": expected_category,
            "expected_priority": expected_priority,
            "correct": correct,
            "raw_answer": answer.replace("\n", " ").strip()
        }

        results.append(result)

        status = "Correct" if correct else "Incorrect"

        print(f"\nTicket: {ticket['id']}")
        print(f"Predicted: {predicted_category}, {predicted_priority}")
        print(f"Expected:  {expected_category}, {expected_priority}")
        print(f"Result:    {status}")

    correct_count = sum(item["correct"] for item in results)
    accuracy = (correct_count / len(tickets)) * 100

    print("\n" + "-" * 55)
    print(f"{version.upper()} Accuracy: {correct_count}/{len(tickets)}")
    print(f"Accuracy: {accuracy:.2f}%")

    return results, accuracy


# Save predictions and accuracy into files
def save_results(all_results, accuracy_summary):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    csv_file = RESULTS_DIR / "predictions.csv"

    with open(csv_file, "w", newline="", encoding="utf-8") as file:
        columns = [
            "version",
            "ticket_id",
            "predicted_category",
            "predicted_priority",
            "expected_category",
            "expected_priority",
            "correct",
            "raw_answer"
        ]

        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()
        writer.writerows(all_results)

    summary_file = RESULTS_DIR / "accuracy_summary.txt"

    with open(summary_file, "w", encoding="utf-8") as file:
        file.write("System Prompts and Zero-Shot Results\n")
        file.write("=" * 40 + "\n\n")

        for version, accuracy in accuracy_summary.items():
            correct_count = sum(
                row["correct"]
                for row in all_results
                if row["version"] == version
            )

            file.write(
                f"{version.upper()}: {correct_count}/10 "
                f"({accuracy:.2f}%)\n"
            )

    print("\nResults saved successfully!")
    print(f"Predictions: {csv_file}")
    print(f"Accuracy summary: {summary_file}")


# Main program
def main():
    load_dotenv()

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        print("Gemini API key not found. Check your .env file.")
        return

    model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

    client = genai.Client(api_key=api_key)

    tickets = load_tickets()

    if len(tickets) != 10:
        print("Please provide exactly 10 customer tickets.")
        return

    all_results = []
    accuracy_summary = {}

    print("\nSystem Prompts and Zero-Shot Classification")
    print(f"Model: {model}")
    print(f"Total tickets: {len(tickets)}")

    for version in PROMPT_VERSIONS:

        results, accuracy = evaluate_prompt(
            client,
            model,
            version,
            tickets
        )

        all_results.extend(results)
        accuracy_summary[version] = accuracy

    save_results(all_results, accuracy_summary)

    print("\nFinal Accuracy Comparison")
    print("=" * 40)

    for version, accuracy in accuracy_summary.items():
        print(f"{version.upper()}: {accuracy:.2f}%")

    print("\nAll experiments completed!")


if __name__ == "__main__":
    main()
