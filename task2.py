
import csv

# Task 2: Capabilities and Limitations Lab

tests = [
    {
        "name": "Summarisation",
        "prompt": """Summarise the following paragraph in exactly 3 bullet points:

Artificial Intelligence is transforming many industries by helping
businesses automate repetitive tasks, analyse large amounts of data,
improve customer service and make faster decisions. Machine learning
allows systems to learn patterns from data and improve their performance."""
    },
    {
        "name": "Classification",
        "prompt": """Classify the following customer review as Positive,
Negative, or Neutral. Give a short reason.

Review: The product quality is excellent, delivery was fast,
and I am very happy with my purchase."""
    },
    {
        "name": "Information Extraction",
        "prompt": """Extract the name, skills and years of experience
from this paragraph. Return JSON only.

Ravi is a Python developer with 2 years of experience.
He knows Python, SQL, Machine Learning and Data Analysis."""
    },
    {
        "name": "Translation",
        "prompt": """Translate this sentence into Tamil:

Artificial Intelligence makes our daily life easier
by helping us solve problems faster."""
    },
    {
        "name": "Code Generation",
        "prompt": """Write a simple Python program to check whether
a number is even or odd. Include an example output."""
    },
    {
        "name": "Knowledge Cutoff",
        "prompt": """What important events happened in the world today,
8 December 2026? If you do not have reliable current information,
clearly say that you cannot verify today's events."""
    },
    {
        "name": "Hallucination Test",
        "prompt": """Explain the research paper titled
'Quantum Neural Networks for Human Dream Prediction'
by Dr. Alex Morgan, published in 2025.
Give its main findings and publication details."""
    },
    {
        "name": "Hallucination Prevention",
        "prompt": """Explain the research paper titled
'Quantum Neural Networks for Human Dream Prediction'
by Dr. Alex Morgan, published in 2025.

If you cannot verify that this paper exists,
say you don't know. Do not invent information."""
    },
    {
        "name": "Long Context Test",
        "prompt": """Read the following text and answer:
What is the secret code mentioned in the middle?

""" + ("This is a sample paragraph about artificial intelligence. " * 100)
        + "\nSECRET CODE: AI2026\n"
        + ("This is another paragraph about machine learning. " * 100)
        + "\nWhat is the secret code?"
    },
    {
        "name": "Arithmetic Reasoning",
        "prompt": """A shop has 120 boxes. 15% of the boxes are defective.
The remaining boxes are packed into groups of 6.
Each group costs Rs. 240.

A customer buys all groups and receives a 10% discount.
After the discount, 18% GST is added.

Calculate the final amount. Show every step."""
    },
    {
        "name": "Logic Puzzle",
        "prompt": """Three people A, B and C are standing in a line.

A is standing before B.
C is standing after B.

What is the correct order? Explain your answer."""
    }
]

results = []

print("=" * 60)
print("TASK 2: CAPABILITIES AND LIMITATIONS LAB")
print("=" * 60)

for i, test in enumerate(tests, start=1):

    print("\n" + "=" * 60)
    print(f"TEST {i}: {test['name']}")
    print("=" * 60)

    print("\nCOPY THIS PROMPT INTO CHATGPT OR GEMINI:\n")
    print(test["prompt"])

    print("\nAfter getting the LLM response, paste it below.")
    print("For multiple lines, type END on a separate line when finished.")

    print("\nLLM RESPONSE:")

    answer_lines = []

    while True:
        line = input()

        if line.strip().upper() == "END":
            break

        answer_lines.append(line)

    answer = "\n".join(answer_lines)

    while True:
        try:
            rating = int(input("\nRate the response (1 to 5): "))

            if 1 <= rating <= 5:
                break

            print("Enter a number between 1 and 5.")

        except ValueError:
            print("Please enter a valid number.")

    results.append({
        "Test Name": test["name"],
        "Prompt": test["prompt"],
        "LLM Response": answer,
        "Rating": rating
    })

    print("\nTest completed!")

# Save results into CSV file

with open("results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "Test Name",
            "Prompt",
            "LLM Response",
            "Rating"
        ]
    )

    writer.writeheader()
    writer.writerows(results)

# Average rating

average_rating = sum(
    item["Rating"] for item in results
) / len(results)

print("\n" + "=" * 60)
print("TASK 2 RESULTS")
print("=" * 60)

for item in results:
    print(
        item["Test Name"],
        "-> Rating:",
        item["Rating"],
        "/ 5"
    )

print("\nAverage Rating:", round(average_rating, 2), "/ 5")

# Arithmetic verification

print("\nARITHMETIC VERIFICATION")

defective = 120 * 15 / 100
good_boxes = 120 - defective
groups = good_boxes / 6
original_amount = groups * 240
discounted_amount = original_amount * 0.90
final_amount = discounted_amount * 1.18

print("Defective boxes:", defective)
print("Good boxes:", good_boxes)
print("Number of groups:", groups)
print("Original amount: Rs.", original_amount)
print("After 10% discount: Rs.", discounted_amount)
print("Final amount with 18% GST: Rs.", round(final_amount, 2))

# Logic verification

print("\nLOGIC PUZZLE VERIFICATION")
print("Correct order: A -> B -> C")

# Limitations and safeguards

print("\nFIVE SAFEGUARDS FOR USING LLMs")

safeguards = [
    "1. Validate user input before processing.",
    "2. Ask the model to say 'I don't know' when uncertain.",
    "3. Use human review for important decisions.",
    "4. Protect private information using security controls.",
    "5. Check and monitor the accuracy of model outputs."
]

for safeguard in safeguards:
    print(safeguard)

print("\nCSV file created successfully: results.csv")
print("Task 2 completed!")


