# Titanic Survival Prediction – Containerized ML Application

This repository contains an end-to-end, production-style machine learning project built using a real Kaggle dataset. The project demonstrates how to train an ML model, serve it via an API, expose it through a user-friendly UI, and deploy the entire system using Docker and Docker Compose.

The primary goal of this project is to build practical skills in Docker, ML deployment, and service-oriented architecture, rather than focusing solely on model accuracy.

---

## High-Level Architecture

```
User
 └── Streamlit UI (Port 8501)
       └── FastAPI ML API (Port 8000)
             └── Trained ML Model (scikit-learn)
```

All services are containerized and orchestrated using Docker Compose.

---

## Features

- Real-world dataset from Kaggle (Titanic)
- Offline model training using scikit-learn
- Production-style ML inference API using FastAPI
- User-friendly web UI using Streamlit
- Fully containerized with Docker
- Multi-service orchestration with Docker Compose
- Health checks, logging, and environment-based configuration

---

## Tech Stack

- Language: Python 3.11
- Machine Learning: scikit-learn, pandas
- API Framework: FastAPI, Uvicorn
- UI Framework: Streamlit
- Containerization: Docker
- Orchestration: Docker Compose

---

## Dataset

- Source: Kaggle – Titanic: Machine Learning from Disaster
- Target Variable: Survived
- Feature Types: Numerical and categorical

The dataset is used to demonstrate realistic preprocessing, feature engineering, and model training.

---

## Project Structure

```
ml-docker-titanic/
│
├── app/                    # FastAPI application
│   ├── main.py
│   └── schemas.py
│
├── ui/                     # Streamlit UI
│   ├── streamlit_app.py
│   ├── requirements.txt
│   └── Dockerfile
│
├── training/               # Model training code
│   └── train.py
│
├── models/                 # Saved model artifact
│   └── model.joblib
│
├── Dockerfile              # API Dockerfile
├── docker-compose.yml      # Multi-service orchestration
├── requirements.txt        # API dependencies
├── .dockerignore
├── .gitignore
└── README.md
```

---

## How to Run the Project

### Prerequisites

- Docker Desktop (Windows, macOS, or Linux)
- Git (optional, for cloning)

---

### Run with Docker Compose

From the project root:

```bash
docker compose up --build
```

Docker Compose will:
- Build the ML API image
- Build the Streamlit UI image
- Start both services on the same Docker network

---

### Access the Application

- Streamlit UI: http://localhost:8501
- FastAPI Docs (Swagger): http://localhost:8000/docs
- Health Check: http://localhost:8000/health

---

## Using the Application

1. Open the Streamlit UI
2. Enter passenger details:
   - Passenger class
   - Sex
   - Age
   - Fare
   - Embarked port
3. Click Predict
4. View survival prediction and probability

---

## Training the Model (Optional)

If you want to retrain the model locally (outside Docker):

```bash
pip install -r requirements.txt
python training/train.py
```

This will:
- Load the Kaggle Titanic dataset
- Preprocess features
- Train a RandomForest classifier
- Save the model to models/model.joblib

---

## Example API Request

Endpoint: POST /predict

Request Body:

```json
{
  "Pclass": 1,
  "Sex": "female",
  "Age": 29,
  "Fare": 211.3375,
  "Embarked": "C"
}
```

Response:

```json
{
  "survived": 1,
  "survival_probability": 0.89
}
```

---

## Docker and MLOps Concepts Demonstrated

- Separation of training and inference
- Model artifact versioning
- Environment-based configuration
- Health checks for services
- Structured logging
- Multi-container networking
- Production-aligned local development

---

## Intended Learning Outcomes

This project demonstrates the ability to:

- Build and deploy ML models in a production-style environment
- Design service-oriented ML systems
- Containerize Python applications
- Use Docker Compose for orchestration
- Expose ML models via APIs and UIs

---

## Possible Extensions

- Add MLflow for experiment tracking
- Log predictions to a database (PostgreSQL)
- Add Redis for caching
- Add CI/CD with GitHub Actions
- Deploy to cloud (AWS ECS or Kubernetes)

---

## License

This project is intended for learning and portfolio purposes.

---

## Author

Built as a hands-on learning project to develop practical skills in Machine Learning, Docker, and MLOps.

