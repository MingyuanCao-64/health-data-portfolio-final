# 🏥 Health Data Portfolio: Clinical Trials Dashboard

[![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=FastAPI&logoColor=white)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)](https://www.docker.com/)
[![AWS](https://img.shields.io/badge/AWS-%23FF9900.svg?style=for-the-badge&logo=amazon-aws&logoColor=white)](https://aws.amazon.com/)

**Live Demo:** [http://3.26.93.53](http://3.26.93.53) *(Deployed on AWS EC2)*

## 🚀 Project Overview

The **Health Data Portfolio** is a production-ready, full-stack web application designed to manage, visualize, and analyze clinical trial data. 

Built to demonstrate end-to-end software engineering capabilities, this project goes beyond a simple CRUD app. It features a microservice architecture, robust data cleaning pipelines, automated background tasks, and a fully containerized cloud deployment strategy.

## ✨ Key Features & Technical Highlights

* **Interactive Data Visualizations (Chart.js):** Dynamic, real-time rendering of clinical trial phases and recruitment statuses. The charts seamlessly re-render and morph based on user-applied filters.
* **Application-Level Data Aggregation:** Engineered a custom Python aggregation pipeline using `collections.Counter` and `.strip()` to clean legacy database entries and eliminate hidden whitespace characters, ensuring flawless UI rendering without altering the underlying SQL schema.
* **Microservice Integration (FastAPI):** Implemented a high-performance FastAPI microservice running in an isolated Docker container to handle complex "Biomarker Efficacy Analysis," demonstrating seamless inter-service communication via REST APIs.
* **Automated Background Tasks:** Configured `APScheduler` (Cronjobs) to run silent backend scans, automatically flagging clinical trials that have not been updated in over 30 days.
* **Production-Grade Cloud Deployment:** Containerized the entire application, database, and microservice using `Docker Compose`. Deployed to an AWS EC2 Ubuntu instance and secured behind an Nginx Reverse Proxy.

## 🛠️ Tech Stack

* **Frontend:** HTML5, CSS3, Bootstrap 5, Vanilla JavaScript, Chart.js
* **Backend (Main):** Python, Django, Django ORM
* **Backend (Microservice):** Python, FastAPI
* **Database:** PostgreSQL
* **DevOps & Infrastructure:** Docker, Docker Compose, AWS EC2 (Ubuntu), Nginx Reverse Proxy

## ⚙️ Running the Project Locally

If you would like to run this project on your local machine, ensure you have [Docker](https://www.docker.com/) installed, then follow these steps:

1. **Clone the repository:**
    ```bash
    git clone [https://github.com/MingyuanCao-64/health-data-portfolio-final.git](https://github.com/MingyuanCao-64/health-data-portfolio-final.git)
    cd health-data-portfolio-final
    ```

2. **Build and spin up the containers:**
    ```bash
    docker compose up --build
    ```

3. **Apply database migrations (in a new terminal):**
    ```bash
    docker compose exec web python manage.py migrate
    ```

4. **Access the application:**
    * Main App: `http://localhost:8000`
    * Admin Panel: `http://localhost:8000/admin`
    * FastAPI Microservice Docs: `http://localhost:8001/docs`

## 👨‍💻 Author

**Mingyuan Cao**
* **Email:** [mingyuan.cao64@gmail.com]
