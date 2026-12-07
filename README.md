# BEEP Job Feed API

A Python-based job feed containing 325 fictional job postings, with fresher filtering and job search functionality.

## Features

- Fresher-only job feed
- Case-insensitive city filtering
- Role/title search
- Duplicate job removal
- Newest-first sorting
- REST API using Flask

## Installation

```bash
pip install -r requirements.txt
```

## Run tests

```bash
python -m pytest -q
```

## Start API

```bash
python app.py
```

## API Endpoint

GET /jobs

### Query Parameters

- city: Filter by city
- q: Search by job title
- fresher_only: true or false (default: true)

### Example

GET /jobs?city=Pune&q=analyst

## Technologies

Python, Flask, Pytest, JSON