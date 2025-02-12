#!/bin/bash

scriptDirectory=$( cd -- "$( dirname -- "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )
export FLASK_APP="$scriptDirectory/runPythonBackend.py"

# Check if migrations directory exists
if [ ! -d "migrations" ]; then
    echo "Initializing migrations directory..."
    flask db init
    if [ $? -ne 0 ]; then
        echo "Failed to initialize migrations"
        exit 1
    fi
fi

# Generate migration
echo "Generating migration..."
flask db migrate -m "$1"
if [ $? -ne 0 ]; then
    echo "Failed to generate migration"
    exit 1
fi

# Prompt user to review
read -p "Please review the migration script in migrations/versions/. Continue with upgrade? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "Applying migration..."
    flask db upgrade
    if [ $? -eq 0 ]; then
        echo "Migration successful!"
    else
        echo "Migration failed"
        exit 1
    fi
else
    echo "Migration cancelled"
    exit 1
fi