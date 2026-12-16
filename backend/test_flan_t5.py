import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

MODEL_NAME = "google/flan-t5-small"

print("Loading FLAN-T5 tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading FLAN-T5 model...")
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

prompt = """
You are a helpful customer support agent at Aanchal Boutique.

Customer message: My dress is too small. Can I exchange it?

Write a short, friendly and professional response.
Acknowledge the sizing problem.
Explain that the customer should share their order number so the team can assist.
Do not repeat sentences.
Do not invent exchange policies.
Write the actual response, not instructions.
"""

inputs = tokenizer(
    prompt,
    return_tensors="pt",
    truncation=True
)

print("\nGenerating response...")

with torch.no_grad():
    outputs = model.generate(
    **inputs,
    max_new_tokens=80,
    num_beams=4,
    do_sample=False,
    repetition_penalty=1.8,
    no_repeat_ngram_size=3,
    early_stopping=True
)

reply = tokenizer.decode(
    outputs[0],
    skip_special_tokens=True
)

print("\nGenerated Reply:")
print(reply)