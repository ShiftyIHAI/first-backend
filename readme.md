# First Backend

This is just a small demo app for a fastapi backend.

## Setup

```bash
python -m venv .venv              # Create virtual environment
source .venv/bin/activate         # Activate virtual environment
pip install -r requirements.txt   # Install required pacakges
```

## How to run

```bash
source .venv/bin/activate     # (if not already done)
uvicorn main:app --reload     # If it says port 8000 is already in use, add --port 8001
```
