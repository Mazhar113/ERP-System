# Simple OpenAI client wrapper. Set OPENAI_API_KEY and optionally OPENAI_MODEL in env.
import os
try:
    import openai
except Exception:
    openai = None

API_KEY = os.getenv('OPENAI_API_KEY')
MODEL = os.getenv('OPENAI_MODEL', 'gpt-4o-mini')

def ensure():
    if openai is None:
        raise RuntimeError('openai package not installed in environment')
    if not API_KEY:
        raise RuntimeError('OPENAI_API_KEY not set in environment')

def ask(prompt, max_tokens=512):
    ensure()
    openai.api_key = API_KEY
    resp = openai.ChatCompletion.create(
        model=MODEL,
        messages=[{'role':'user','content':prompt}],
        max_tokens=max_tokens
    )
    return resp.choices[0].message.content
