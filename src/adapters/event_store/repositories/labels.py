from contextlib import AbstractContextManager
from typing import Callable

from sqlalchemy.orm import Session


class LabelsRepository:
    def __init__(
        self, get_session: Callable[[], AbstractContextManager[Session]]
    ) -> None:
        self.get_session = get_session
