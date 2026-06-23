from enum import Enum


class Environment(str, Enum):
    DEV = "dev"
    QA = "qa"
    PROD = "prod"