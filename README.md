# Json Path List

Run locally with Python 3.10+ using only the standard library.

## Input
A JSON document, with paths shown as JSON Pointers.

```text
{"lab":[1,2]}
```

## Try it
```sh
python app.py --demo
python app.py < sample.txt
```

## Example output
```text
"/lab/0" 1
"/lab/1" 2
```

## Purpose

List leaf values with escaped JSON Pointer paths.

## Verified sample output

```text
"/lab/0" 1
"/lab/1" 2
```

Run the regression checks with `python -m unittest test_app.py`.
