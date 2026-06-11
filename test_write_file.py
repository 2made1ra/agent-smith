from functions.write_file import write_file
from test_config import TestWrite, WorkingDir


def test() -> None:
    contents = [
        "wait, this isn't lorem ipsum",
        "lorem ipsum dolor sit amet",
        "this should not be allowed",
    ]

    for entry, content in zip(TestWrite, contents):
        result = write_file(WorkingDir.CALCULATOR, entry, content)
        print(result)


if __name__ == "__main__":
    test()
