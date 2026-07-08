# Use a slim, pinned Python base image for reproducible builds.
FROM python:3.13-slim

# Prevent Python from writing .pyc files and force stdout/stderr to be
# unbuffered so logs appear immediately in the container output.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Set the working directory inside the container.
WORKDIR /app

# Install dependencies first so Docker can cache this layer when only
# the application code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# Copy the rest of the project into the image.
COPY . .

# Collect static files (safe to run even if there are none).
RUN python manage.py collectstatic --noinput || true

# Document the port the app listens on.
EXPOSE 8000

# Apply database migrations, then start the development server.
# For production you would place a WSGI server such as gunicorn here.
CMD ["sh", "-c", "python manage.py migrate --noinput && python manage.py runserver 0.0.0.0:8000"]
