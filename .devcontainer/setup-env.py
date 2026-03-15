#!/usr/local/bin/python

import sys
import subprocess
import pathlib

from typing import Final, Optional, Callable, NoReturn

GITHUB_TOKEN_PREFIX: Final = "ghp_"

NETRC_FILE_TEMPLATE: Final = """machine github.com
login __token__
password {github_token}"""


def _validate_github_token(token: str) -> bool:
    if token.startswith(GITHUB_TOKEN_PREFIX):
        return True
    print("You need to provide valid github token")
    return False


def _get_user_input(prompt: str, validator: Optional[Callable[[str], bool]] = None) -> str:
    is_input_valid = False
    while not is_input_valid:
        user_input = input(prompt)
        if not user_input:
            print("Input cannot be empty")
            is_input_valid = False
        elif callable(validator) and not validator(user_input):
            is_input_valid = False
        else:
            is_input_valid = True
            return user_input
    raise RuntimeError("Loop exceeded and no valid input was provided.")


def _write_netrc(token: str) -> None:
    netrc_path = pathlib.Path.home() / ".netrc"
    netrc_path.unlink(missing_ok=True)
    netrc_path.write_text(
        NETRC_FILE_TEMPLATE.format(github_token=token),
        encoding="ascii"
    )


def _write_git_config_parameter(property: str, value: str) -> None:
    args: list[str] = ["git", "config", "--global", property, value]
    subprocess.run(
        args,
        check=True
    )


def main() -> NoReturn:
    name = _get_user_input("Your full name (e.g. Jan Kowalski): ")
    github_token = _get_user_input(
        "Your github token: ", validator=_validate_github_token)
    email = _get_user_input("Your email to use on github: ")

    _write_netrc(github_token)
    (pathlib.Path.home() / ".gitconfig").unlink(missing_ok=True)
    for git_param, git_value in (
        ("user.name", name),
        ("user.email", email),
        ("credential.helper", "netrc"),
        ("url.https://github.com/.insteadOf", "git@github.com:")
    ):
        _write_git_config_parameter(git_param, git_value)
    print("\nWritten git config")
    print("Syncing uv packages...")
    subprocess.run(
        ["uv", "sync"],
        check=True
    )
    print("Environment configured")
    print("RUN IT EVERY TIME YOU GENERATE NEW GITHUB TOKEN")
    sys.exit(0)


if __name__ == "__main__":
    main()
