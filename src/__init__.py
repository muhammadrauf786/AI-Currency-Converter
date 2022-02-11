"""
Day 072 - AI Regex Extractor
src/regex_gen.py

Asks OpenAI to generate a python regex pattern based on natural language requests.
"""

import os
import sys
import json
import openai
from dotenv import load_dotenv

load_dotenv()

def generate_regex_pattern(prompt_text: str, samples: list = None) -> str:
    """Queries OpenAI to write a python regex pattern with at least one capture group."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Static mock regex fallback for invoice extraction tests
        return r"(\d{6})"
        
    client = openai.OpenAI(api_key=key)
    
    samples_str = f"\nSample context values:\n{json.dumps(samples)}" if samples else ""
    
    system_prompt = (
        "You are an expert Python Regex Generator.\n"
        "Generate a raw python regular expression pattern to satisfy the user request.\n"
        "Rules:\n"
        "1. The regex MUST contain at least one capture group '()' representing the target entity to extract.\n"
        "2. Avoid patterns prone to catastrophic backtracking.\n"
        "3. Return ONLY the regex pattern string without code fences or explain tags."
    )
    
    user_prompt = f"Request: {prompt_text}{samples_str}"
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"⚠️ OpenAI regex generation failed: {e}")
        return r"(\d+)"
