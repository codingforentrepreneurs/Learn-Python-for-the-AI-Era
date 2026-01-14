# Third Party Tools

Two types of third party tools:

- Python packages
- API services



## Environment for Python Packages

Versions change, Python virtual environments help managed those versions so they don't break your app.

### Where to find Python packages
- pypi.org (official)
- github

### Two primary ways

_Built-in_ or _manual_
```bash
python3 -m venv venv
source venv/bin/activate
pip install requests
pip freeze > requirements.txt
pip install -r requirements.txt
```
> Always need to remember to activate virtual environment

_uv_
```bash
uv init --python 3.14
uv add requests
uv sync
```
> Always need to remember to use `uv` over `python` directly.


## Requirements for API Services

- API keys which are passwords, but for software to access softare
- An HTTP tool like `requests` or `httpx`
- Sometimes the service builds an "SDK" to make it easier