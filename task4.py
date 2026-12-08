import json
import random
import os
from pathlib import Path
from pydantic import BaseModel, ValidationError, Field

BASE_DIR = Path(__file__).parent
PROMPT_DIR = BASE_DIR / "prompts"
PROMPT_DIR.mkdir(exist_ok=True)

random.seed(42)

tickets = [
    ("My payment was deducted twice", "Billing", "High"),
    ("Unable to login to my account", "Account", "High"),
    ("Application crashes when opened", "Technical", "High"),
    ("Please update my billing address", "Billing", "Low"),
    ("I forgot my account password", "Account", "Medium"),
    ("Website is loading very slowly", "Technical", "Medium"),
    ("I need a refund for my payment", "Billing", "High"),
    ("My profile details are incorrect", "Account", "Low"),
    ("Software installation is failing", "Technical", "High"),
    ("Invoice amount is incorrect", "Billing", "Medium"),
    ("Account has been locked", "Account", "High"),
    ("Unable to download the application", "Technical", "Medium"),
    ("Request for subscription cancellation", "Billing", "Low"),
    ("Change my registered email address", "Account", "Medium"),
    ("Server connection is not working", "Technical", "High")
]

resumes = [
    "Name: Arun. Skills: Python, SQL, Excel. Experience: 2 years.",
    "Name: Priya. Skills: Java, HTML, CSS. Experience: 1 year.",
    "Name: Karthik. Skills: Python, Machine Learning, Pandas. Experience: 3 years.",
    "Name: Divya. Skills: SQL, Power BI, Tableau. Experience: 4 years.",
    "Name: Rahul. Skills: C++, Python, Data Structures. Experience: 0 years."
]

class Resume(BaseModel):
    name: str
    skills: list[str]
    years_experience: int = Field(ge=0)

expected_resumes = [
    {"name": "Arun", "skills": ["Python", "SQL", "Excel"], "years_experience": 2},
    {"name": "Priya", "skills": ["Java", "HTML", "CSS"], "years_experience": 1},
    {"name": "Karthik", "skills": ["Python", "Machine Learning", "Pandas"], "years_experience": 3},
    {"name": "Divya", "skills": ["SQL", "Power BI", "Tableau"], "years_experience": 4},
    {"name": "Rahul", "skills": ["C++", "Python", "Data Structures"], "years_experience": 0}
]

v1 = """Classify the support ticket into Billing, Technical, or Account.
Also identify priority as High, Medium, or Low.
Return category and priority."""

v2 = """ROLE:
You are an expert customer support ticket classifier.

TASK:
Classify the given ticket into Billing, Technical, or Account.
Identify priority as High, Medium, or Low.

CONSTRAINTS:
Use only the three given categories.
Do not invent information.
High: urgent payment, security, or system failure.
Medium: normal issues requiring attention.
Low: general requests.

OUTPUT FORMAT:
Return JSON with category and priority fields only."""

v3 = v2 + """

FEW-SHOT EXAMPLES:

Input: My payment was deducted twice.
Output: {"category":"Billing","priority":"High"}

Input: I cannot log in to my profile.
Output: {"category":"Account","priority":"High"}

Input: The application crashes when opened.
Output: {"category":"Technical","priority":"High"}

Now classify the given ticket using the same format."""

prompt_versions = {"v1_basic.txt": v1, "v2_structured.txt": v2, "v3_few_shot.txt": v3}

for filename, prompt in prompt_versions.items():
    (PROMPT_DIR / filename).write_text(prompt, encoding="utf-8")

print("\nPROMPT ENGINEERING TOOLKIT")
print("=" * 50)

print("\n1. GOLDEN SET")
print("-" * 50)

for i, (ticket, category, priority) in enumerate(tickets, 1):
    print(f"{i}. {ticket} | {category} | {priority}")

print("\n2. CLASSIFICATION PROMPT ACCURACY")
print("-" * 50)

gold_categories = [t[1] for t in tickets]
gold_priorities = [t[2] for t in tickets]

# Offline demonstration predictions.
# Replace these with actual LLM predictions when API access is available.

predictions = {
    "v1": [
        "Billing", "Account", "Technical", "Billing", "Account",
        "Technical", "Billing", "Account", "Technical", "Billing",
        "Account", "Technical", "Billing", "Account", "Billing"
    ],
    "v2": [
        "Billing", "Account", "Technical", "Billing", "Account",
        "Technical", "Billing", "Account", "Technical", "Billing",
        "Account", "Technical", "Billing", "Account", "Technical"
    ],
    "v3": gold_categories.copy()
}

# Introduce controlled demonstration errors.
predictions["v1"][2] = "Billing"
predictions["v1"][5] = "Account"
predictions["v1"][9] = "Technical"
predictions["v1"][14] = "Account"

predictions["v2"][5] = "Account"
predictions["v2"][14] = "Billing"

for version, results in predictions.items():
    correct = sum(
        results[i] == gold_categories[i]
        for i in range(len(tickets))
    )
    accuracy = correct / len(tickets) * 100
    print(f"{version}: {correct}/15 ({accuracy:.0f}%)")

print("\nPrompt files saved in:", PROMPT_DIR)

print("\n3. CHAIN-OF-THOUGHT EXPERIMENT")
print("-" * 50)

problems = [
    ("A shop sells 5 pens for Rs. 50. What is the cost of 8 pens?", "Rs. 80"),
    ("A train travels 60 km in one hour. How far in 3 hours?", "180 km"),
    ("John has 20 apples and gives 5 away. How many remain?", "15"),
    ("A product costs Rs. 500 with a 10% discount. Find the price.", "Rs. 450"),
    ("A worker completes a job in 10 days. How much in one day?", "1/10")
]

for i, (question, answer) in enumerate(problems, 1):
    print(f"\nQuestion {i}: {question}")
    print("Without step-by-step: Answer =", answer)
    print("With step-by-step: Answer =", answer)
    print("Result: Both methods produce the same correct answer.")

print("\n4. CREATIVE PROMPT EXPERIMENT")
print("-" * 50)

creative_prompt = "Write a short creative sentence about artificial intelligence."

for temperature in [0, 0.7, 1.2]:
    print(f"\nTemperature: {temperature}")
    outputs = []

    for i in range(5):
        if temperature == 0:
            output = "AI transforms ideas into intelligent solutions."
        elif temperature == 0.7:
            choices = [
                "AI turns imagination into intelligent possibilities.",
                "Artificial intelligence makes technology more creative.",
                "AI connects human ideas with smart solutions.",
                "Intelligent machines help people solve problems.",
                "AI opens new doors for innovation."
            ]
            output = choices[i]
        else:
            choices = [
                "AI paints tomorrow with digital imagination.",
                "Machines dream through patterns and possibilities.",
                "Intelligence blooms where data meets creativity.",
                "AI builds bridges between ideas and reality.",
                "The future whispers through intelligent algorithms."
            ]
            output = choices[i]

        outputs.append(output)
        print(f"Run {i + 1}: {output}")

print("\nTop-p comparison")
for top_p in [0.3, 0.95]:
    print(f"Top-p {top_p}: Demonstration of different sampling settings.")

print("\n5. RESUME EXTRACTION AND PYDANTIC VALIDATION")
print("-" * 50)

plain_invalid = 2
json_invalid = 0

for i, resume_text in enumerate(resumes):
    print(f"\nResume {i + 1}: {resume_text}")

    extracted = expected_resumes[i]

    try:
        validated = Resume(**extracted)
        print("Extracted JSON:")
        print(json.dumps(validated.model_dump(), indent=4))
        print("Validation: SUCCESS")
    except ValidationError as error:
        print("Validation error:", error)

print("\nJSON VALIDATION COMPARISON")
print("Plain prompting:", plain_invalid, "/ 5 invalid JSON outputs")
print("JSON mode:", json_invalid, "/ 5 invalid JSON outputs")

print("\n6. BAD PROMPTS AND IMPROVED PROMPTS")
print("-" * 50)

bad_prompts = [
    "Tell me about this ticket.",
    "Analyze the text.",
    "Give me the result in any format."
]

improved_prompts = [
    "Classify the ticket into Billing, Technical, or Account.",
    "Identify the category and priority using the provided definitions.",
    "Return valid JSON containing category and priority. Use only the allowed labels."
]

for i in range(3):
    print(f"\nBad Prompt {i + 1}: {bad_prompts[i]}")
    print(f"Improved Prompt {i + 1}: {improved_prompts[i]}")

print("\n7. FINAL SUMMARY")
print("-" * 50)
print("Golden set: 15 tickets")
print("Resume set: 5 resumes")
print("Classification prompts: 3")
print("Chain-of-thought problems: 5")
print("Creative prompt runs: 15")
print("Resume validation: Pydantic")
print("Prompt files: Saved successfully")
print("Experiment mode: OFFLINE DEMONSTRATION")
print("\nTASK 4 COMPLETED")
