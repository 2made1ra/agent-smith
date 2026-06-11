from enum import Enum


class WorkingDir(str, Enum):
    def __str__(self):
        return self.value

    CALCULATOR = "calculator"


class TargetDir(str, Enum):
    def __str__(self):
        return self.value

    CURRENT_DIR = "."
    BIN_DIR = "/bin"
    OUTSIDE_DIR = "../"
    PKG_DIR = "pkg"


class TargetFile(str, Enum):
    def __str__(self):
        return self.value

    LOREM = "lorem.txt"
    MAIN = "main.py"
    CALCULATOR = "pkg/calculator.py"
    CAT = "/bin/cat"


class TestWrite(str, Enum):
    def __str__(self) -> str:
        return self.value

    LOREM = "lorem.txt"
    MORELOREM = "pkg/morelorem.txt"
    TMP = "/tmp/temp.txt"


RUN_CASES = [
    "main.py",
    "main.py",
    "tests.py",
    "../main.py",
    "nonexistent.py",
    "lorem.txt",
]

RUN_CASES_ARGS = [None, ["3 + 5"], None, None, None, None]
