# Cutlist

<p align="center"><img src="assets/banner.svg" alt="Cutlist animated banner" width="100%"></p>

**A deterministic one-dimensional cutting planner that groups requested lengths into stock boards while accounting for saw kerf.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A list of required lengths is easy to underestimate when every cut removes a little material. Cutlist produces a first-fit-decreasing plan and makes the kerf allowance visible.

## Features

- Rejects non-positive lengths and pieces longer than the stock board.
- Accounts for kerf between cuts on the same board.
- Uses best-fit placement after sorting cuts from longest to shortest.
- Reports per-board used length and remaining waste.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py --stock 2400 --kerf 3 900 850 700 500 400\npython3 main.py --stock 3000 --kerf 3 --json 1200 1200 600 600
```

## Example

```text\nStock 1: 900 + 850 + 500 | used 2256 | waste 144\nStock 2: 700 + 400 | used 1103 | waste 1297\n```

## Layout and tests

- `main.py` — application and CLI
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — CI test workflow

```bash
python3 -m unittest discover -s tests -v
```

## Notes

This is a planning heuristic, not a guarantee of globally optimal material use. Measure actual stock and account for blade width, end trimming and defects.

## Contributing

Include a small, non-sensitive fixture for parser changes and tests for new behavior.

## License

MIT. See [LICENSE](LICENSE).
