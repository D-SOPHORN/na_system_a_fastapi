# SOP: let your AI set up and run this project (Windows)

ចម្លងអត្ថបទទាំងអស់ខាងក្រោមបន្ទាត់ `--- COPY FROM HERE ---` ហើយបិទភ្ជាប់ទៅ AI របស់អ្នក
(Claude Code, Cursor, Copilot Chat, ChatGPT…)។ AI នឹងដំឡើង និងរត់ project ឲ្យអ្នក។

Copy everything below the `--- COPY FROM HERE ---` line and paste it into your AI
(Claude Code, Cursor, Copilot Chat, ChatGPT…). The AI will set up and run the project for you.

--- COPY FROM HERE ---

You are helping me set up and run a FastAPI + MongoDB class project on my Windows PC.
Repo: https://github.com/D-SOPHORN/na_system_a_fastapi

Work step by step. Use PowerShell. Run each command yourself if you can run commands;
otherwise give me one command at a time and wait for my output before the next step.
After every step, check the result. If a step fails, fix it before moving on.
Do not skip the checks.

## Step 1: Check the tools

Run:

    git --version
    py --version
    docker --version
    docker info

- Python must be 3.10 or newer. If `py` is missing, tell me to install Python 3.12
  from https://www.python.org/downloads/ and tick "Add python.exe to PATH".
- If `git` is missing, tell me to install Git from https://git-scm.com/download/win
- If `docker` is missing or `docker info` fails, tell me to install and START
  Docker Desktop (https://www.docker.com/products/docker-desktop/), wait until it
  says "Engine running", then run `docker info` again.

## Step 2: Get the code

Run this in the folder where I keep my projects (e.g. `cd $HOME\Documents`):

    git clone https://github.com/D-SOPHORN/na_system_a_fastapi.git
    cd na_system_a_fastapi
    copy .env.example .env

If the folder already exists, run `git pull` inside it instead of cloning.

## Step 3: Python environment

    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install "fastapi[standard]" pymongo

If PowerShell says running scripts is disabled, run once:

    Set-ExecutionPolicy -Scope CurrentUser RemoteSigned

then activate again. Check: the prompt starts with `(.venv)` and
`python -c "import fastapi, pymongo; print('ok')"` prints `ok`.

## Step 4: Start MongoDB

    docker compose up -d mongodb
    docker ps

Check: a container named `mongodb` is `Up` with port `27017`.

- If port 27017 is already in use, another MongoDB is running. Ask me before
  stopping anything. Do not delete containers or volumes you did not create.
- If the name `mongodb` is already taken by an old container of mine, ask me
  before removing it.

## Step 5: Test the database from the terminal

    cd fastapi
    python -c "import db; db.create_collection('user'); db.create_user('MY NAME', 'MY ID'); db.read_user()"
    cd ..

Ask me for my name and student ID first and use them instead of `MY NAME` / `MY ID`.
Check: the output is a list that contains my name.

## Step 6: Run the API

    fastapi dev fastapi/main.py

Leave it running. In a second PowerShell window check:

    Invoke-RestMethod http://127.0.0.1:8000/user

Check: it returns the user from Step 5. Then tell me to open
http://127.0.0.1:8000/docs in the browser, where I can try every route
(GET/POST/PUT/DELETE `/user`) with "Try it out" -> "Execute".

## Step 7: Report

Tell me in short:
- which steps passed,
- what you changed or fixed,
- how to start it again next time:

      cd <project folder>
      .venv\Scripts\Activate.ps1
      docker compose up -d mongodb
      fastapi dev fastapi/main.py

## Rules for you (the AI)

- Do not edit `db.py` or `main.py` unless a step fails because of them; if you must,
  show me the change first.
- Never commit or push to the repo. It is not mine.
- Never put passwords in chat messages or new files. They stay in `.env`.
- Ask before deleting anything.
