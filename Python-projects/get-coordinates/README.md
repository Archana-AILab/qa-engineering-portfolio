
# Coordinates Program

## Overview

A Python application that retrieves the geographical coordinates of a city using the [Open-Meteo Geocoding API](https://geocoding-api.open-meteo.com/v1/search).

The program accepts a city name, sends an HTTP request to the API, processes the JSON response, and returns the latitude and longitude of the first matching location.

The application is containerized using Docker, allowing it to run in a consistent environment without requiring the user to install project dependencies directly on their machine.

## Features

- Retrieves geographical coordinates using a city name.
- Makes HTTP requests using Python's `requests` library.
- Processes JSON responses and extracts latitude and longitude.
- Handles cases where no matching location is returned.
- Uses a Python virtual environment for dependency management.
- Runs inside a Docker container.

## Technologies Used

- **Python** – application logic and data processing
- **Requests** – HTTP requests to the geocoding API
- **Open-Meteo Geocoding API** – location search and coordinate data
- **Docker** – application containerization
- **Git and GitHub** – version control and project hosting

## Project Structure

```text
Coordinates_Program/
├── get_geodata.py
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

Additional files, such as input CSV files or scripts, may be included depending on your project setup.

## Prerequisites

To run the program locally:

- Python 3.12 or a compatible Python version
- pip
- Internet access

To run the containerized version:

- Docker Desktop or another Docker installation

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/coordinates-program.git
cd coordinates-program
```

Replace `YOUR_USERNAME` and the repository name with your actual GitHub details.

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install requests
```

### 5. Run the program

```bash
python get_geodata.py
```

The program prints the latitude and longitude returned by the API for the specified city.

## Run with Docker

### 1. Build the Docker image

Run this command from the project directory containing the Dockerfile:

```bash
docker build -t coordinates-program .
```

### 2. Run the container

```bash
docker run --rm coordinates-program
```

The program executes inside the container and displays its output in the terminal.

### 3. Check the Docker image

```bash
docker images
```

### 4. Check running containers

```bash
docker ps
```

The container may not appear in `docker ps` after execution because `--rm` automatically removes it when the program finishes.

## Learning Outcomes

This project demonstrates practical experience with:

- Python functions, dictionaries and conditional statements
- Making HTTP requests and handling JSON responses
- Working with external APIs
- Managing Python dependencies using virtual environments
- Creating Docker images and running containers
- Using Git and GitHub to maintain a project

## Future Improvements

- Support multiple city names from a CSV file.
- Save retrieved coordinates to a CSV file.
- Add error handling for network failures and unsuccessful API responses.
- Add automated tests using pytest.
- Allow the city name to be provided as a command-line argument.

## Data Source

Location information is retrieved from the [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api).

## License

This project is available for learning and demonstration purposes. Add a licence file if you intend to specify permissions for reuse and distribution.
