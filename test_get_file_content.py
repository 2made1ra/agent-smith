from functions.get_file_content import get_file_content
from test_config import TargetFile, WorkingDir


def test() -> None:
    for entry in TargetFile:
        result = get_file_content(WorkingDir.CALCULATOR, entry)
        result_len = len(result)

        print(f"{entry} length: {result_len}")
        print(f"{entry} truncated: {'truncated' in result}")
        if entry != TargetFile.LOREM:
            print(result)
        print("\n")


if __name__ == "__main__":
    test()
