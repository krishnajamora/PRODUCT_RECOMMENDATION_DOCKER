Product Recommendation System with Docker
Project Overview

This project demonstrates a full-stack product recommendation system using:

Backend: Python Flask API serving recommendations using a dummy ML model (DummyRecommender).

Frontend: Streamlit app to interact with users and display recommendations.

Database: MongoDB (optional, for future enhancements).

Docker: Each component runs in its own container for isolated, reproducible environments.

The project showcases Docker best practices, container orchestration with docker-compose, and API testing with Postman.

Features

Dummy recommendation engine (replaceable with a real ML model).

REST API backend with Flask.

Interactive frontend with Streamlit.

Containers for backend, frontend, and database.

Easy deployment using Docker Compose.

API testable via Postman.

Project Structure
PRODUCT_RECOMMENDATION_DOCKER/
│
├─ backend/
│   ├─ app.py             # Flask app serving recommendations
│   ├─ model_class.py     # DummyRecommender class definition
│   ├─ train_model.py     # Script to generate model.pkl
│   ├─ model.pkl          # Pickled DummyRecommender (generated)
│   ├─ requirements.txt   # Backend dependencies
│   └─ Dockerfile         # Backend Dockerfile
│
├─ frontend/
│   ├─ app.py             # Streamlit frontend app
│   ├─ requirements.txt   # Frontend dependencies
│   └─ Dockerfile         # Frontend Dockerfile
│
└─ docker-compose.yml     # Orchestrates backend, frontend, and DB

Setup and Run Locally
1. Backend Setup

Navigate to backend folder:

cd backend


Generate the model file:

python train_model.py


This creates model.pkl for the backend.

Build backend Docker image:

docker compose build backend


Start backend container:

docker compose up -d backend


Verify backend is running:

docker ps


You should see the backend container with port 5000.

Test backend API with Postman:

POST http://localhost:5000/recommend

Body (JSON):

{
  "user_id": 1
}


Expected response:

{"recommendations":["B","C","D","E","A"]}

2. Frontend Setup

Build frontend Docker image:

docker compose build frontend


Start frontend container:

docker compose up -d frontend


Verify frontend is running:

docker ps


You should see the frontend container with port 8501.

Open browser:

http://localhost:8501


Enter a user_id → click Get Recommendations → recommendations fetched from backend.

3. Database (MongoDB)

MongoDB runs automatically via Docker Compose (port 27017).

Currently not connected to backend; reserved for future use.

4. Stop All Containers
docker compose down


Stops all containers but keeps images for future use.

Commands Summary
Action	Command
Build all services	docker compose build
Start all services	docker compose up -d
Stop all services	docker compose down
Check running containers	docker ps
View backend logs	docker compose logs backend -f
View frontend logs	docker compose logs frontend -f
Notes

Make sure model.pkl is generated before building the backend Docker image.

If you update DummyRecommender or train_model.py, regenerate model.pkl and rebuild backend.

API can be tested in Postman or directly via frontend Streamlit app.

Move project outside OneDrive if Docker hangs (recommended).

Postman Testing

Method: POST

URL: http://localhost:5000/recommend

Headers: Content-Type: application/json

Body Example:

{
  "user_id": 3
}


Response Example:

{"recommendations":["D","E","A","B","C"]}

Conclusion

This project demonstrates a modular Dockerized application combining backend ML logic and a frontend UI. It is easily extendable to integrate real ML models and a database-backed recommendation system.
