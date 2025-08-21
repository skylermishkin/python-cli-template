# App
This repo provides a python CLI.
## Users
### Install
Download the `.whl` file released/packaged with this repo. Then install it using
```
python -m pip install path/to/app/dist/app-0.1.0-py3-none-any.whl
```
This should prepare all dependencies and install the new CLI in your terminal. You can now do things like
```
app --help
```
## Developers
### Environment
Personally, I like to use `pyenv` and `virtualenv` as in [this guide](https://realpython.com/intro-to-pyenv/) to control my pythons. However you do things, we suggest using:
- python 3.11.2
### One-time setup
We use [pre-commit](https://pre-commit.com/index.html) to maintain code standards - install and initialize it for this repo.
Install required libraries:
```
pip install -r requirements.txt
```
### Local development
Pre-commit should cover most of the key things to do locally.
Assuming you're using some type of environment virtualization, make sure to freeze any changed dependencies
```
pip freeze > requirements.txt
```
Branching guidelines:
- `main` is the core branch, reserved for the most production-ready code
- `dev` is a lower-tier branch, used for testing and final development before promotion
- `<feature>` use feature branches from `develop` to prototype new things
### Testing
We test with `pytest` and `unittest`. To run the tests, execute something like
```
python -m pytest
```
### Building and Deployment
This repo uses conventional python packaging standards with `pyproject.toml`. Test a build locally in edit-mode using
```
python -m pip install -e .
```
Here's how you can build the wheel (which we attach to new releases)
```
python3 -m build --wheel
```
