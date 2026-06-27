from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
import torch

MODEL_NAME = "google/flan-t5-small"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

FAQ = {
    "hi": "Hello! How can I help you today?",
    "hello":"Hello! How can I help you today?"'',
    "are you there": "Yes, I am here . How can I help you?",
    "help": "Sure, tell me your issue and I will help.",
    "hours": "Our support hours are 9 AM to 6 PM.",
    "contact": "You can contact support through email or phone.",
    "refund": "Refunds are processed according to our policy.",
    "bye": "Goodbye! Have a nice day."
}
def get_response(user_input):
    text = user_input.lower().strip()

    for key, value in FAQ.items():
        if key in text:
            return value 
        
    
    prompt = f"You are a helpful and customer support chatbot. Answer briefly and clearly: {user_input}"

    inputs = tokenizer(prompt,retur_tensors="pt", truncation=True)

    with torch.no_grad():
        outputs = model.generate(
            **inputs,
            max_new_tokens=60,
            num_beams=4,
            early_stopping=True
        )

    reply = tokenizer.decode(outputs[0], skip_special_tokens=True).strip()

    if not reply:
        reply = "I am here, but I could not generate a response. Please ask again. "

    return reply
