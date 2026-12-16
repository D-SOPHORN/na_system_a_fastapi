# na_system_a

Run the API (from this folder):

    source .venv/bin/activate
    fastapi dev fastapi/main.py

Docs: http://127.0.0.1:8000/docs

Databases: `docker compose up -d` (MongoDB 27017, PostgreSQL 5432).

## Windows

Easiest: paste [SOP-AI.md](SOP-AI.md) into your AI and it sets everything up.

Needs Python 3.12, Docker Desktop and Git. In PowerShell, from this folder:

    git clone https://github.com/D-SOPHORN/na_system_a_fastapi.git
    cd na_system_a_fastapi
    copy .env.example .env
    py -m venv .venv
    .venv\Scripts\Activate.ps1
    pip install "fastapi[standard]" pymongo
    docker compose up -d mongodb
    fastapi dev fastapi/main.py

Docs: http://127.0.0.1:8000/docs

If PowerShell blocks `Activate.ps1`, run once:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`

Use the MongoDB CRUD from the terminal (in the `fastapi` folder):

    cd fastapi
    python -c "import db; db.create_user('YOUR NAME', 'YOUR ID'); db.read_user()"

Connect to another MongoDB (e.g. the class server over Tailscale) by setting
the host and port first (PowerShell):

    $env:MONGO_HOST = "server"
    $env:MONGO_PORT = "8080"
    python -c "import db; db.read_user()"

In `cmd` use `set MONGO_HOST=server` and `set MONGO_PORT=8080` instead.
