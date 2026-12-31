# FilterLens

A hate speech detection tool for Kenyan English, Kiswahili and Sheng (Group 12).
It will sort text into neutral, offensive or hate speech.

**Status:** project structure only. No model is trained yet, so classification returns "No trained model yet".

## Requirements

- Ubuntu 24.04 (or similar)
- Git
- Python 3.10 or newer
- Node.js 20.19+ or 22.12+

```bash
sudo apt update
sudo apt install -y git curl python3-venv python3-pip
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash
source ~/.bashrc
nvm install 22
```

## Get the code

```bash
git clone https://github.com/simonmwaura/FilterLens.git
cd FilterLens
```

To push changes, you need to be added as a collaborator and sign in with an SSH key or token.

## Run the backend (terminal 1)

From the project folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
cd backend
pytest
uvicorn app.main:app --reload
```

API documentation: http://localhost:8000/docs

## Run the frontend (terminal 2)

From the project folder:

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:5173

## Daily workflow

```bash
git pull
git add .
git commit -m "Describe your change"
git push
```

## Folders

- `frontend/` React interface
- `backend/` FastAPI server, services and database
- `datasets/` data cleaning script (data files are not committed)
- `notebooks/` exploration and model training
- `documentation/` architecture, API and testing notes

## Prepare the data

1. Download the zip from https://www.kaggle.com/datasets/edwardombui/hatespeech-kenya and save it as `datasets/raw/kaggle.zip`.
2. Accept the access terms at https://huggingface.co/datasets/afrihate/afrihate and create a Read token.
3. From the project folder:

```bash
source .venv/bin/activate
pip install -r backend/requirements.txt
hf auth login
python datasets/clean_data.py
```

The output is `train.csv`, `val.csv` and `test.csv` in `datasets/processed/`.
