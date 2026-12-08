
import tiktoken
import json


def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    """
    Prices are calculated per 1 million tokens.
    """
    input_cost = (input_tokens / 1_000_000) * price_in
    output_cost = (output_tokens / 1_000_000) * price_out

    total_cost = input_cost + output_cost

    return total_cost


def count_tokens(text, encoding):
    return len(encoding.encode(text))


def calculate_words_per_token(text, token_count):
    words = len(text.split())

    if token_count == 0:
        return 0

    return words / token_count


def main():

    print("=" * 65)
    print("LLM MODELS, TOKENS AND COST ANALYSIS")
    print("=" * 65)

    encoding = tiktoken.get_encoding("cl100k_base")

    texts = {
        "Sentence": "Large language models can understand and generate human language.",

        "Paragraph": (
            "Artificial intelligence is transforming modern businesses. "
            "Large language models can summarize documents, answer questions, "
            "generate code and assist customer support teams. "
            "They can also extract useful information from unstructured data."
        ),

        "Page": (
            "Large language models are trained using large amounts of text data. "
            "They use neural network architectures called transformers. "
            "Transformers use attention mechanisms to understand relationships "
            "between words and tokens. These models can perform several tasks "
            "such as summarization, translation, classification and question "
            "answering. Businesses use these models to improve productivity "
            "and automate repetitive tasks. However, language models can produce "
            "incorrect information and may have limitations in reasoning, "
            "accuracy and context understanding. Therefore, companies should "
            "test their models before using them in real-world applications. "
        ) * 8,

        "JSON": json.dumps({
            "name": "Ravi",
            "role": "Data Analyst",
            "skills": ["Python", "SQL", "Machine Learning"],
            "experience": 2,
            "location": "India"
        }),

        "Tamil Sentence": "செயற்கை நுண்ணறிவு தொழில்நுட்பம் உலகை மாற்றுகிறது."
    }

    print("\nTOKEN COUNT AND WORDS PER TOKEN")
    print("-" * 65)

    token_results = {}

    print(
        f"{'Text Type':<18}"
        f"{'Words':<12}"
        f"{'Tokens':<12}"
        f"{'Words/Token':<15}"
    )

    print("-" * 65)

    for name, text in texts.items():

        tokens = count_tokens(text, encoding)
        words = len(text.split())

        ratio = calculate_words_per_token(text, tokens)

        token_results[name] = tokens

        print(
            f"{name:<18}"
            f"{words:<12}"
            f"{tokens:<12}"
            f"{ratio:.3f}"
        )

    print("\nCONTEXT WINDOW COMPARISON")
    print("-" * 65)

    context_windows = {
        "8K Context": 8192,
        "128K Context": 131072
    }

    for name, tokens in token_results.items():

        print(f"\n{name}: {tokens} tokens")

        for context_name, limit in context_windows.items():

            if tokens <= limit:
                print(f"{context_name}: FITS")
            else:
                print(f"{context_name}: DOES NOT FIT")

    print("\nMONTHLY API COST ESTIMATION")
    print("-" * 65)

    chats_per_day = 1000
    input_per_chat = 1500
    output_per_chat = 400
    days_per_month = 30

    monthly_input_tokens = (
        chats_per_day * input_per_chat * days_per_month
    )

    monthly_output_tokens = (
        chats_per_day * output_per_chat * days_per_month
    )

    print("Chats per day:", chats_per_day)
    print("Days per month:", days_per_month)

    print("Monthly input tokens:", monthly_input_tokens)
    print("Monthly output tokens:", monthly_output_tokens)

    print("\nMODEL COST COMPARISON")
    print("-" * 65)

    models = {
        "GPT example": (1.00, 5.00),
        "Claude example": (1.00, 5.00),
        "Gemini example": (0.30, 2.50)
    }

    for model, prices in models.items():

        price_in, price_out = prices

        cost = estimate_cost(
            monthly_input_tokens,
            monthly_output_tokens,
            price_in,
            price_out
        )

        print(f"{model}: ${cost:.2f} per month")

    print("\nCOST CALCULATION EXAMPLE")
    print("-" * 65)

    example_cost = estimate_cost(
        1500,
        400,
        1.00,
        5.00
    )

    print("Input tokens: 1500")
    print("Output tokens: 400")
    print("Input price: $1 per million tokens")
    print("Output price: $5 per million tokens")
    print(f"Cost per chat: ${example_cost:.8f}")

    print("\nANALYSIS COMPLETED SUCCESSFULLY")


if __name__ == "__main__":
    main()
