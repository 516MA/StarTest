@echo off
set ENVS=dev test stage

echo 🚀 Starting test execution across environments...

for %%E in (%ENVS%) do (
    echo ------------------------------------------------
    echo 🧪 Running tests for: %%E
    echo ------------------------------------------------
    pytest -m login --env=%%E --html=reports/report_%%E.html --self-contained-html
)

echo ✅ All tests completed. Reports are available in /reports
pause