# Conversation Memory Module

## Features
- Store user interactions
- Retrieve conversation history
- Prevent duplicate entries
- Memory size control
- FastAPI endpoints

## Run Project

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## API Endpoints

### Store Data
POST /store

### Get History
GET /history?limit=10
