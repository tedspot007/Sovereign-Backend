# Sovereign Backend API
from fastapi import FastAPI
import stripe
import os
from dotenv import load_dotenv

load_dotenv()
app = FastAPI()

@app.get('/')
def read_root():
    return {'status': 'Sovereign Backend Operational'}
