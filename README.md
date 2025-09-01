# Research Assistant API

## Project Overview
Research Assistant API is a FastAPI service that periodically retrieves the latest papers from arXiv.
It uses a scheduler to download PDFs for configured categories and stores them locally for further analysis.

## Environment Setup
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd research-assistant-api
   ```
2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```
3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```
4. *(Optional)* Configure settings by creating a `.env` file. See `app/core/config.py` for available options.

## Running the Application
Start the API server with Uvicorn:
```bash
uvicorn app.main:app --reload
```
The scheduler runs in the background and periodically downloads PDFs into the `data/raw` directory.

## Contribution Guidelines
1. Fork the repository and create a new branch for your feature or bugfix.
2. Ensure all dependencies are installed and run the test suite:
   ```bash
   pytest
   ```
3. Commit your changes with clear messages and open a pull request.
4. Describe your changes and link any relevant issues in the PR description.

