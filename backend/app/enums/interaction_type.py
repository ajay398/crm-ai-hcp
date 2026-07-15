from enum import Enum


class InteractionType(str, Enum):
    VISIT = "VISIT"
    CALL = "CALL"
    EMAIL = "EMAIL"
    CHAT = "CHAT"