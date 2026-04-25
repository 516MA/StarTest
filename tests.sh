#!/bin/bash
ENVIRONMENTS=("dev" "test" "stage")

echo "🚀 Starting test execution across environments..."

for ENV in "${ENVIRONMENTS[@]}"
do
    echo "------------------------------------------------"
    echo "🧪 Running tests for: $ENV"
    echo "------------------------------------------------"
    pytest --env=$ENV --html=reports/report_$ENV.html --self-contained-html
done

echo "✅ All tests completed. Reports are available in /reports"