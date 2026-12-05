# ci-practice

A small practice project for the CI/CD course on [myOpenSDET](https://myopensdet.github.io/).

It holds a tiny shop module and its tests. In the course you add a GitHub Actions
pipeline to it, one lesson at a time, and watch it run.

- `shop/cart.py`: the code under test (prices, coupons, shipping)
- `tests/`: the pytest tests
- `requirements.txt`: the packages the tests need

Run the tests on your computer:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
python -m pip install -r requirements.txt
python -m pytest
```

All data here is made up. Never put real passwords, tokens or customer data in this repository.

The pipelines live in `.github/workflows/`.
