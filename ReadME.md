***FastAPI - SQL Alchemy***

models.py act as the ORM models for the application

schemas.py
**Pydantic schemas:**
- Automatic validation: (str, int, bool) => Every fields are present or not
- Parsing from raw data (JSON or dicts) => Converting Json to python object
- Serialization (JSON to dicts) => After all works, obj to JSON
- Error messages (When data is invalid)

