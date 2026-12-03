#!/bin/sh
# Exit immediately if any command fails
set -e

#1. run pre start commands
echo "Running start tasks...."
flask db upgrade

# 2. Hand over control to Docker/Render
echo "Starting app..."
exec "$@"