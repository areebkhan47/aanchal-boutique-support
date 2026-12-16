from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

MODEL_NAME = "gpt2"

print("Loading GPT-2 tokenizer...")
tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

print("Loading GPT-2 model...")
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)

# GPT-2 does not have a separate padding token.
tokenizer.pad_token = tokenizer.eos_token

prompt = """Customer: My order is late.
Support: Hello! We're sorry your order is delayed. Please share your order number so we can check its status and help you.

Customer: I want to exchange my dress because it is too small.
Support:"""

inputs = tokenizer(prompt, return_tensors="pt")

print("\nGenerating response...\n")

with torch.no_grad():
    outputs = model.generate(
    **inputs,
    max_new_tokens=80,
    do_sample=True,
    temperature=0.5,
    top_p=0.85,
    repetition_penalty=1.2,
    no_repeat_ngram_size=3,
    pad_token_id=tokenizer.eos_token_id
)

generated_text = tokenizer.decode(
    outputs[0][inputs["input_ids"].shape[1]:],
    skip_special_tokens=True
)

generated_text = generated_text.strip().split("\n")[0]

print("\nGenerated Reply:")
print(generated_text)