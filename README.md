# FIPE API Tests — Pytest (Brazil Car Prices API)

Automated API tests for the **FIPE Vehicle API (Parallelum)** using **Pytest** and **Requests**.

The FIPE API provides public data about vehicle brands, models, and pricing in Brazil. This project focuses on validating REST API responses and JSON structure.

---

## How to run

### 1. Clone repository

```bash
git clone https://github.com/PiotrBystron/pytest-parallelum-api.git
```

```bash
cd pytest-parallelum-api

```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv
```

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the tests and generate an HTML test report

```bash
pytest --html=report.html --self-contained-html
```

A detailed report will be generated as report.html in the project folder.
