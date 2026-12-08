
import numpy as np
import matplotlib.pyplot as plt

print("TASK 3: TRANSFORMER CONCEPTS IN CODE")

X = np.array([
    [1, 0, 1, 0],
    [0, 2, 0, 2],
    [1, 1, 1, 1],
    [2, 0, 2, 0]
], dtype=float)

WQ = np.eye(4)
WK = np.eye(4)
WV = np.eye(4)

Q = X @ WQ
K = X @ WK
V = X @ WV

d = Q.shape[1]
scores = Q @ K.T / np.sqrt(d)

def softmax(x):
    exp_x = np.exp(x - np.max(x, axis=1, keepdims=True))
    return exp_x / np.sum(exp_x, axis=1, keepdims=True)

attention_weights = softmax(scores)
output = attention_weights @ V

print("\nAttention Weights (4x4):")
print(np.round(attention_weights, 4))

print("\nRow Sums:")
print(np.sum(attention_weights, axis=1))

print("\nAttention Output:")
print(np.round(output, 4))

print("\nVerification:")
for i, total in enumerate(np.sum(attention_weights, axis=1)):
    print(f"Row {i + 1} sum = {total:.4f}")

num_heads = 2
head_dim = 2

Q_heads = np.split(Q, num_heads, axis=1)
K_heads = np.split(K, num_heads, axis=1)
V_heads = np.split(V, num_heads, axis=1)

head_outputs = []

print("\nTwo-Head Multi-Head Attention:")

for i in range(num_heads):
    q = Q_heads[i]
    k = K_heads[i]
    v = V_heads[i]

    head_scores = q @ k.T / np.sqrt(head_dim)
    head_weights = softmax(head_scores)
    head_output = head_weights @ v

    head_outputs.append(head_output)

    print(f"\nHead {i + 1} Attention Matrix:")
    print(np.round(head_weights, 4))

concatenated = np.concatenate(head_outputs, axis=1)

print("\nConcatenated Output:")
print(np.round(concatenated, 4))

W_output = np.eye(4)
final_output = concatenated @ W_output

print("\nFinal Output After Projection:")
print(np.round(final_output, 4))

positions = 10
dimensions = 8

def positional_encoding(position, d_model):
    encoding = np.zeros((position, d_model))

    for pos in range(position):
        for i in range(0, d_model, 2):
            angle = pos / (10000 ** (i / d_model))
            encoding[pos, i] = np.sin(angle)

            if i + 1 < d_model:
                encoding[pos, i + 1] = np.cos(angle)

    return encoding

PE = positional_encoding(positions, dimensions)

print("\nPositional Encoding (10x8):")
print(np.round(PE, 4))

plt.figure(figsize=(10, 5))
plt.imshow(PE, aspect="auto", cmap="viridis")
plt.colorbar(label="Encoding Value")
plt.xlabel("Embedding Dimension")
plt.ylabel("Position")
plt.title("Sinusoidal Positional Encoding")
plt.xticks(range(dimensions))
plt.yticks(range(positions))
plt.tight_layout()
plt.savefig("positional_encoding.png")
plt.show()

print("\nHugging Face BERT and GPT-2 Examples:")

try:
    from transformers import pipeline

    fill_mask = pipeline(
        "fill-mask",
        model="bert-base-uncased"
    )

    sentence = "Artificial intelligence is a [MASK] technology."
    bert_result = fill_mask(sentence)

    print("\nBERT Fill-Mask:")
    print("Input:", sentence)

    for result in bert_result[:3]:
        print(
            result["token_str"],
            "Score:",
            round(result["score"], 4)
        )

    text_generator = pipeline(
        "text-generation",
        model="gpt2"
    )

    prompt = "Artificial intelligence is"

    gpt_result = text_generator(
        prompt,
        max_new_tokens=40,
        num_return_sequences=1,
        do_sample=False,
        pad_token_id=50256
    )

    print("\nGPT-2 Text Generation:")
    print(gpt_result[0]["generated_text"])

except Exception as e:
    print("\nHugging Face model could not run.")
    print("Error:", str(e))
    print("Check internet connection and installed packages.")

print("\nEncoder-Only vs Decoder-Only Models:")

explanation = [
    "1. Encoder-only models such as BERT understand input text.",
    "2. They use bidirectional attention to understand context.",
    "3. Decoder-only models such as GPT-2 generate text.",
    "4. They use causal attention to predict the next token.",
    "5. Transformers process sequences in parallel during training and capture long-range relationships using attention.",
    "6. They scale efficiently and support transfer learning better than traditional RNN architectures."
]

for line in explanation:
    print(line)

print("\nTASK 3 COMPLETED")
