# Secure-2FA-API

**Real-time telecom risk engine for authentication**

## Setup your environment

### VS code setup

- clone repo if you haven't already

  > `git clone https://github.com/Stereopapa/secure-2FA-API`
    - or pull latest changes
      > `git pull origin dev`

- step into project directory and switch to dev branch:

  > `git checkout dev`

- generate your github token _`settings -> developer settings -> Tokens (classic)`_
    - minimum permissions `repo`, `workflow`, `write: discussion`

- it is recommended to edit your **.env** DB secrets _(if you cannot run **.sh** scripts, try Git Bash)_ with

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

### Pycharm setup

#### Prerequisite

- Pycharm Pro version 2025.3.3+
- Docker Desktop
- git

**Updating PyCharm** — the easiest way is through JetBrains Toolbox

**Free Pro** — if you are a student, you can get a free Pro licence at https://www.jetbrains.com/shop/eform/students.
After registration, activate it in PyCharm via Help → Register.

#### Steps

##### WSL2 Ubuntu Setup

1. Install Ubuntu in WSL2 (run in PowerShell as Admin):
   > `wsl --install -d Ubuntu`

   If WSL2 did not open automatically after installation, run:
   > `wsl -d Ubuntu`

2. Configure PyCharm to use Docker via WSL2:
    - Go to **Settings → Build, Execution, Deployment → Docker**
    - Select **WSL** and choose **Ubuntu** from the dropdown
    - Verify **Connection successful** is shown
    - Click **OK**

##### SSH Key Setup (WSL2)

1. Generate SSH key:
   > `ssh-keygen -t ed25519 -C "your_github_username-desktop-wsl2"`

   Press Enter for all prompts to use default location (`~/.ssh/id_ed25519`).

2. Configure SSH agent to start automatically — open `~/.bashrc` with nano:
   > `nano ~/.bashrc`

   Scroll to the bottom and add:

```bash
    # Start SSH agent and add key automatically
    eval "$(ssh-agent -s)"
    ssh-add ~/.ssh/id_ed25519
```

    Save with `Ctrl+O` → Enter, exit with `Ctrl+X`. Then reload:
    > `source ~/.bashrc`

3. Add public key to GitHub:
   > `cat ~/.ssh/id_ed25519.pub`

   Copy the output, then go to:
   **GitHub → Settings → SSH and GPG keys → New SSH key** → paste and save.

4. Verify:
   > `ssh -T git@github.com`

   Expected output: `Hi <username>! You've successfully authenticated`

##### Clone and build and setup dev container

**Note:** `setup-env` script is only required for VS Code setup. PyCharm configures the environment automatically.

1. Clone the repository in WSL2:
   > `git clone git@github.com:dream-team8/secure-2fa-api.git`
   > `cd secure-2fa-api`
   > `git checkout dev`

2. Set up DB credentials (Optional): If you want to use custom database credentials instead of the defaults from
   `.env.example`, run the following script and fill in your preferred username and password:
   > `./.devcontainer/set-db-creds.sh`

3. On the PyCharm Welcome screen go to **Remote Development → Dev Containers → New Dev Container**, then:
    - Select **From Local Project**
    - Click **...** and navigate to `\\wsl.localhost\Ubuntu\home\<your_username>\<picked-path>`
    - Click **Build Container And Continue**
    - If you encounter an IDE Backend error during setup, click **Restart** to retry

4. After the build completes, click **Trust Project** — PyCharm will open the project.

5. If PyCharm did not detect the interpreter automatically (**No Interpreter** shown in the bottom right corner):
    - Click **No Interpreter → Add New Interpreter → Add Local Interpreter**
    - Configure as follows:
        - Environment: **Select existing**
        - Type: **uv**
        - Path to uv: `/usr/bin/uv`
        - Environment: `/workspaces/secure2fa-api/.venv/bin/python`
    - Click **OK**

6. You can also set up a run configuration to run the app directly from anywhere in code:
    - In the top right corner click **Current File → Edit Configurations**
    - Click **+** in the top left corner → select **uv run**
    - Set **Script** field to `/workspaces/secure2fa-api/app/main.py`
    - Click **Apply**

#### PyCharm Plugin Configuration

##### Ruff

1. Go to **Settings → Python → Tools → Ruff**
    - Check **Enable**
    - Set **Execution mode** to **Path**
    - Set **Executable** to `/workspaces/secure2fa-api/.venv/bin/ruff`
    - Click **Apply**
2. Go to **Tools → Actions on Save**
    - Check **Reformat code**
    - Click **OK**

##### Mypy

1. Go to **Settings → Tools → Mypy**
    - Select **Mypy executable**
    - Set path to `/workspaces/secure2fa-api/.venv/bin/mypy`
    - Set **Config file** to `/workspaces/secure2fa-api/pyproject.toml`
    - Click **Apply → OK**

#### Test Configuration

- `python --version` — expected: `Python 3.12.x`
- `uv --version` — expected: `uv 0.10.x`
- password:<as_set> `psql -h db -U <User> -d secure2fa_db -c "\conninfo"` — expected:
  `You are connected to database "secure2fa_db"`
- `uv run uvicorn app.main:app --host 0.0.0.0 --port 8000` — open `http://localhost:8000/docs` in your browser

## Branch naming and pull requests

To ensure readability and consistency of commit history, branch naming conventions are as follows:

- A branch name consists of three elements - **PG index**, **Jira task number** and **appropriate description**

- These elements are divided by `/`

- Example branch name:
  > `s123456/47/dev-container-setup`
- If there is no Jira task, use `misc` instead of the task number:
  > `s123456/misc/update-readme`

### Pull Requests

**_DO NOT MAKE DIRECT PUSHES TO `dev` BRANCH!!!_**

Every time you start working on something, create feature branch.

First, make sure you are on the `dev` branch and pull the latest changes:

> `git checkout dev`
> `git pull`

Then, create a new feature branch with:

> `git checkout -b <branch_name>`

or _(newer git command)_:

> `git switch -c <branch_name>`

Once you are ready to push your changes, push your branch to the remote repo. For the first push, you need to set the
upstream branch:

> `git push -u origin <branch_name>`

After that, create a **Pull Request** on GitHub with the `dev` branch as the **base** and your branch as the **compare
**. Add an appropriate description and wait for a code review. After the PR passes the **CI pipeline** and review, it
can be merged into `dev`

_Note: after first push with upstream, you can use `git push` without the -u flag_
