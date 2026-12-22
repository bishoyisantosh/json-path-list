"""A JSON document, with paths shown as JSON Pointers.

Run python app.py --demo or python app.py < input.txt
Example input:
{"lab":[1,2]}
"""
import sys


EXAMPLE = "{\"lab\":[1,2]}"


def require(condition):
    if not condition:
        raise ValueError("Check input range or format")


def report(raw):
    require(raw.strip())
    import json
    def visit(value, path=""):
        if isinstance(value, (dict, list)) and value:
            pairs = value.items() if isinstance(value, dict) else enumerate(value)
            for key, item in pairs:
                part = str(key).replace("~", "~0").replace("/", "~1")
                visit(item, path + "/" + part)
        else:
            print(json.dumps(path), json.dumps(value, ensure_ascii=False))
    visit(json.loads(raw))


if __name__ == "__main__":
    if sys.argv[1:] == ["--help"]:
        print(__doc__)
    else:
        try:
            report(EXAMPLE if sys.argv[1:] == ["--demo"] else sys.stdin.read())
        except (ValueError, ArithmeticError, IndexError, RecursionError):
            sys.exit("Invalid input. Run python app.py --help for an example.")
