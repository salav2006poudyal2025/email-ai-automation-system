import json
import os
from groq import Groq
from app.core.config import settings

client = Groq(api_key=settings.GROQ_API_KEY) if settings.GROQ_API_KEY else None

def process_email_with_ai(subject: str, sender: str, body: str, thread_context: str = "") -> dict:
    if not client:
        return {"error": "Groq API key not configured"}
        
    prompt_path = os.path.join(os.path.dirname(__file__), "../../../prompts/master_prompt.txt")
    try:
        with open(prompt_path, "r") as f:
            master_prompt = f.read()
    except Exception as e:
        return {"error": f"Could not read master prompt: {str(e)}"}
        
    formatted_prompt = master_prompt.format(
        subject=subject,
        sender=sender,
        body=body,
        thread_context=thread_context
    )
    
    try:
        completion = client.chat.completions.create(
            model="llama3-8b-8192", # using free tier LLaMA 3
            messages=[
                {
                    "role": "system",
                    "content": formatted_prompt
                }
            ],
            temperature=0.2,
            max_tokens=1024,
            response_format={"type": "json_object"}
        )
        
        response_text = completion.choices[0].message.content
        return json.loads(response_text)
    except Exception as e:
        print(f"AI Processing error: {e}")
        return {"error": "Failed to process with AI"}
