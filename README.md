# Dockerized Python Application

This walkthrough explains how to build and run the provided containerized Python Flask application. The project is neatly structured with a simple `app.py`, `requirements.txt`, `.dockerignore`, and a `Dockerfile`.

## Project Structure

- **`app.py`**: A minimal Flask application with two routes. It serves as your main entry point.
- **`requirements.txt`**: Pinpoints the dependencies (`Flask`, `Werkzeug`) required for your container to run the app.
- **`.dockerignore`**: Ensures unneeded files (like virtual environments and `__pycache__`) are never copied into the Docker image, minimizing the container size.
- **`Dockerfile`**: The blueprint that tells Docker exactly how to build a container image containing your application. 

## Dockerfile Breakdown

```dockerfile
# We start with a slim Python 3.11 base image. 
# Slim images significantly reduce the footprint of your application container!
FROM python:3.11-slim

# Prevent Python from dropping `.pyc` files on disk
ENV PYTHONDONTWRITEBYTECODE=1 

# Keep stdout unbuffered so logging works precisely when viewing docker logs
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# We selectively copy the requirement list first to capitalize on Docker layer caching for pip install.
COPY requirements.txt .

# Install dependencies (no cache dir makes the image even smaller)
RUN pip install --no-cache-dir -r requirements.txt

# Bring the rest of our app code into the system
COPY . .

# Finally, configure the container to execute Python and listen on port 5000.
EXPOSE 5000
CMD ["python", "app.py"]
```

## How to Run This Locally

Verify you have Docker installed and running on your local machine, then open up a terminal inside your new project directory (`c:\Users\lenovo\Desktop\dnyaneshwari work 2025\deploy python`).

**Step 1: Build the Docker image**
```bash
docker build -t simple-flask-app .
```
This tells Docker to look at the `.`, find the `Dockerfile`, and compile your container tagged as `simple-flask-app`.

**Step 2: Run the containerized app**
```bash
docker run -p 5000:5000 simple-flask-app
```
This maps port 5000 of your local machine to port 5000 inside the container. 

**Step 3: Test the App!**
Open your web browser and navigate to:
[http://localhost:5000](http://localhost:5000)

If everything worked, you should see the JSON payload returned by your Flask application indicating that the containerized environment is fully operational! 

## Submission Details

In order to submit this assignment:
1. Run the commands above.
2. Go to your browser and test the URL.
3. Take a screenshot of the browser page and optionally your terminal output.
4. Upload either the screenshot/demo or zip up the project folder with the `Dockerfile` inside!
