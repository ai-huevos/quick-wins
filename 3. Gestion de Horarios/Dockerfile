FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Install python dependencies
COPY pyproject.toml .
# We use pip to install from pyproject.toml (poetry export is cleaner but let's just use pip for simplicity if possible, 
# or install poetry. For now, assuming user might run pip install .)
# Actually, let's just specific requirements.txt or install poetry.
# To keep it simple and robust:
RUN pip install poetry
RUN poetry config virtualenvs.create false
RUN poetry install --without dev --no-interaction --no-ansi

# Copy app code
COPY . .

# Expose port
EXPOSE 8000

# Run
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
