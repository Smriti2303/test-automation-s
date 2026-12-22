# Interactive QA runner

[**Launch interactive workbench**](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=tests) · [Original code](https://github.com/Smriti2303/test-automation-s/tree/main) · [Portfolio](https://smriti2303.github.io/smriti-portfolio/)

## What it does

Add arithmetic cases, execute assertions, inspect actual and expected results and export.

**Scope:** Browser-based sample workspace. Changes are local to the active session; no production system is connected.

## Visual preview

[![Actual tested application interface](https://raw.githubusercontent.com/Smriti2303/smriti-portfolio/main/demos/lab/screenshots/tests.jpg)](https://smriti2303.github.io/smriti-portfolio/demos/lab/?project=tests)

Screenshot captured by the portfolio browser test workflow. Select it to launch the workbench.

## Run locally

No installation is needed for the browser workbench. From the repository root, run:

```bash
python -m http.server 8080
```

Open `http://localhost:8080/workbench/`. Reset sample restores the original fixtures. Toggle Theme to switch light/dark appearance. CSV exports neutralize spreadsheet formula prefixes.

```bash
node --test workbench/test.cjs
```

The tests cover shared data-processing functions. Responsive, interactive checks run in the [portfolio repository](https://github.com/Smriti2303/smriti-portfolio/actions).

## Python API tests

`pip install -r requirements.txt`, then `python -m pytest testAutomationPytest.py -q`. The tests use FastAPI TestClient directly; no server needs to be started.

