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

#### Branch naming and pull requests

To ensure readability and consistency of commit history, branch naming conventions are as follows:

- A branch name consists of three elements - **PG index**, **Jira task number** and **appropriate description**

- These elements are divided by `/`

- Example branch name:
  > `s123456/47/dev-container-setup`

###### Pull Requests

**_DO NOT MAKE DIRECT PUSHES TO `dev` BRANCH!!!_**

Every time you start working on something, create feature branch.

First, make sure you are on the `dev` branch and pull the latest changes:

> `git checkout dev`
> `git pull`

Then, create a new feature branch with:

> `git checkout -b <branch_name>`

or _(newer git command)_:

> `git switch -c <branch_name>`

Once you are ready to push your changes, push your branch to the remote repo. For the first push, you need to set the upstream branch:

> `git push -u origin <branch_name>`

After that, create a **Pull Request** on GitHub with the `dev` branch as the **base** and your branch as the **compare**. Add an appropriate description and wait for a code review. After the PR passes the **CI pipeline** and review, it can be merged into `dev`

_Note: after first push with upstream, you can use `git push` without the -u flag_
