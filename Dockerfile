FROM python:3.10-slim

# Set the working directory
WORKDIR /usr/src

# Copy requirements and install dependencies
COPY requirements.txt /usr/src/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the entire application code
COPY . .

ENV PYTHONPATH="/usr/src"

# Set the entrypoint
CMD ["python", "/usr/src/app/main.py"]
