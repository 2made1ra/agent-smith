from functions.get_files_info import get_files_info
from test_config import TargetDir, WorkingDir


def test() -> None:
    labels = {
        TargetDir.CURRENT_DIR: "current",
    }

    for entry in TargetDir:
        result = get_files_info(WorkingDir.CALCULATOR, entry)
        label = labels.get(entry, entry)
        print(f"Result for {label} directory:")
        print(result)


if __name__ == "__main__":
    test()
