# Secure-2FA-API

**Real-time telecom risk engine for authentication**

#### Setup your environment

- clone repo if you haven't already

  > `git clone https://github.com/Stereopapa/secure-2FA-API`
  - or pull latest changes
    > `git pull origin dev`

- step into project directory and switch to dev branch:

  > `git checkout dev`

- generate your github token _`settings -> developer settings -> Tokens (classic)`_
  - minimum permissions `repo`, `workflow`, `write: discussion`

- it is recommended to edit your .env DB secrets (if you cannot run .sh scripts, try Git Bash) with

  > `./.devcontainer/set-db-creds.sh`

- open VS Code in main project directory (make sure Docker Desktop is running)
- install **Docker** and **Dev containers** extensions
- click `Reopen in container` in the right hand bottom corner
- wait for docker to build container image
- from the container run `setup-env` to configure your environment
- install recommended extensions?
- test configuration with
  - > `python --version`
  - > `uv --version`
  - > `psql -h db -U <user> -d secure2fa_db -c "\conninfo"`
  - > `uv run uvicorn app.main:app --host 0.0.0.0 --port 8000`

If everything works, congrats, you have setup your environment :)
