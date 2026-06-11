from functions.run_python_file import run_python_file
from test_config import RUN_CASES, RUN_CASES_ARGS, WorkingDir


def test() -> None:
    for case, args in zip(RUN_CASES, RUN_CASES_ARGS):
        result = run_python_file(WorkingDir.CALCULATOR, case, args)
        print(result)


if __name__ == "__main__":
    test()
