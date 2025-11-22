from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title='ai-service')
app.add_middleware(
    CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*']
)

class NLRequest(BaseModel):
    user: str
    prompt: str

@app.post('/parse')
async def parse(req: NLRequest):
    text = req.prompt.lower()
    # quick intent detections
    if 'delayed shipments' in text or 'delays' in text:
        return { 'intent': 'list_delayed_shipments', 'filters': {} }
    if 'forecast' in text or 'forecasting' in text:
        return { 'intent': 'forecast_demand', 'horizon_days': 30 }

    # If OPENAI_API_KEY present, forward to OpenAI to get a suggested intent
    if os.getenv('OPENAI_API_KEY'):
        try:
            from .openai_client import ask
            answer = ask(req.prompt, max_tokens=256)
            return {'intent': 'llm_response', 'text': answer}
        except Exception as e:
            raise HTTPException(status_code=500, detail=f'LLM call failed: {str(e)}')

    return { 'intent': 'unknown', 'text': 'I could not parse that.' }

@app.get('/health')
async def health():
    return {'status':'ok'}
