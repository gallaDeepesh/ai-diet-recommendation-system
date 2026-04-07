# AI Diet Recommendation System using Agentic AI

A full-stack AI-powered diet recommendation system that generates personalized nutrition plans using **Agentic AI**, **Spring Boot**, **React**, and **Groq LLM**.
The system demonstrates microservices architecture, containerization with Docker, and intelligent decision-making using LangChain.

---

# Project Overview

This project builds an intelligent diet recommendation system capable of:

* Understanding user health data
* Calculating BMI and calorie requirements
* Using AI reasoning to generate diet plans
* Storing recommendations in a database
* Running multiple services using Docker Compose

The system follows a real-world microservices architecture.

---

# Technologies Used

Frontend:

* React
* JavaScript
* HTML / CSS

Backend:

* Java
* Spring Boot
* REST APIs

AI Service:

* Python
* LangChain
* Groq LLM

Database:

* MySQL

DevOps:

* Docker
* Docker Compose

---

# System Architecture
<img width="868" height="490" alt="Screenshot 2026-04-06 221308" src="https://github.com/user-attachments/assets/b8980ca8-6b40-4b3a-8dcf-41c6c95ede98" />

```

---

# Features

* Personalized diet recommendation
* BMI calculation
* Calorie calculation
* AI-based decision making
* Microservices architecture
* Docker containerization
* REST API communication
* Scalable system design

---

# Mathematical Model

BMI Formula:

BMI = Weight / Height²

Daily Calorie Calculation:

Daily Calories = BMR × Activity Factor

---

# Project Structure

```
ai-diet-recommendation-system

frontend/
backend/
ai-service/

docker-compose.yml
README.md
.gitignore
.env.example
```

---

# Running the Application

Step 1 — Clone the repository

```
git clone https://github.com/your-username/ai-diet-recommendation-system.git
```

Step 2 — Navigate to project directory

```
cd ai-diet-recommendation-system
```

Step 3 — Create environment file

```
cp .env.example .env
```

Step 4 — Run Docker Compose

```
docker-compose up --build
```

---

# Application URLs

Frontend:

```
http://localhost:3000
```

Backend:

```
http://localhost:8080
```

AI Service:

```
http://localhost:5000
```

---

# Example Input

```
Age: 22
Weight: 75 kg
Height: 170 cm
Goal: Weight Loss
Activity Level: Moderate
```

---

# Example Output

```
BMI: 25.95

Daily Calories: 2000 kcal

Recommended Diet:

Breakfast:
- Oats
- Milk
- Banana

Lunch:
- Brown Rice
- Vegetables
- Dal

Dinner:
- Salad
- Grilled Chicken
```

---

# Future Improvements

* Add user authentication
* Add health tracking dashboard
* Integrate wearable device data
* Deploy using Kubernetes
* Add recommendation history analytics

---

# Resume Description

AI Diet Recommendation System

Built a full-stack AI-powered diet recommendation system using Spring Boot, React, and LangChain integrated with Groq LLM. Implemented microservices architecture and containerized the application using Docker Compose.

---

# Author

Deepesh Galla
B.Tech Computer Science Engineering
GitHub Portfolio Project
