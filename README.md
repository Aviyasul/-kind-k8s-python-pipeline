# Crypto Price Tracker 🚀

A minimal microservices demo: a Flask backend that stores Bitcoin prices in MySQL and a Flask frontend that fetches and displays them.

## 🌟 Overview

This project demonstrates a microservices architecture with a fully containerized stack, deployable via Docker Compose, Kubernetes, or Helm.

## 🏗️ Architecture

- **Frontend:** Flask web UI with a "Fetch Prices" button
- **Backend:** Flask API that fetches Bitcoin prices from CoinGecko and stores them in MySQL
- **Database:** MySQL for persistent price storage
- **Orchestration:** Kubernetes manifests + Helm chart

## ⚙️ How It Works

1. Frontend serves a simple web page with a "Fetch Prices" button
2. When clicked, frontend calls backend `/prices`
3. Backend fetches the latest Bitcoin price from CoinGecko and stores it in MySQL
4. Backend responds with the current price and whether it was saved successfully

## 🛠️ Tech Stack

- **Docker & Docker Compose**
- **Kubernetes**
- **Helm**
- **Python & Flask**
- **MySQL**

## 🚀 Run (Docker Compose)

From `finaltask/`:

```bash
docker compose up --build
```

- Frontend: http://localhost:5002
- Backend API: http://localhost:5001/prices

## 🐳 Quick Build (Docker Images)

```bash
cd backend && docker build -t finaltask-backend-service:latest .
cd ../frontend && docker build -t finaltask-web:latest .
```

## ☸️ Kubernetes (Optional)

Apply manifests:

```bash
kubectl apply -f k8s/
```

## ⎈ Helm (Optional)

```bash
helm install crypto-app helm/
```

## 📁 Key Folders

| Folder | Description |
|--------|-------------|
| `backend/` | Flask API + MySQL persistence |
| `frontend/` | Flask UI that calls the backend |
| `docker-compose.yaml` | Local full-stack setup |
| `k8s/` | Kubernetes manifests |
| `helm/` | Helm chart |

## 📝 Notes

- MySQL credentials: `root` / `123456` (set in `docker-compose.yaml`)
- Backend waits for MySQL on startup