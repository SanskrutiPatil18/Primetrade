# Use a lightweight Python base image
FROM python:3.9-slim-buster

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the working directory
COPY requirements.txt .

# Install the Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire 'project' directory into the container
COPY project/ project/

# Set the entry point for the application
# The command will be executed from the root of the WORKDIR, so 'project/run.py'
ENTRYPOINT ["python", "project/run.py"]
