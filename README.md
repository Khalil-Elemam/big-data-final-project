# Big Data Final Project: Weather Impact on Urban Traffic Analysis

**Term 1 - Faculty of Computing and Data Science**

## 📌 Project Overview
This project implements a **Predictive Data Lake** system to analyze how specific weather conditions (Rain, Visibility, Wind Speed) impact urban traffic congestion and accident risks in London. It leverages a modern Big Data tech stack to move data through a Medallion Architecture (Bronze $\rightarrow$ Silver $\rightarrow$ Gold).

## 🏗️ Architecture
The system is built on a distributed architecture:
*   **Storage:** 
    *   **MinIO:** S3-compatible Object Storage for the Data Lake layers.
    *   **Hadoop HDFS:** Distributed File System for data replication and high availability.
*   **Processing:** Python (Pandas, NumPy) for ETL and specific cleaning pipelines.
*   **Analytics:**
    *   **Monte Carlo Simulation:** Quantifies traffic risk under uncertain weather scenarios.
    *   **Factor Analysis:** Identifies latent drivers (e.g., "Storm Conditions") behind traffic chaos.
*   **Visualization:** Interactive Streamlit Dashboard.

## 👥 Team Members
| Name | ID |
|------|----|
| **Khalil Elemam** | **22010333** |
| Mohammad Gamal | 22010215 |
| Muhammed Emran | 22010211 |
| Ahmed Abdelhamed | 22010022 |
| Moataz Mohamed | 22011663 |
| Kamel Mostafa | 22010377 |
| Ahmed Ayman | 22011557 |

## 🚀 How to Run

### 1. Prerequisites
*   Docker & Docker Compose
*   Python 3.10+

### 2. Start Infrastructure
Start MinIO, HDFS NameNode, and DataNode:
```bash
docker compose up -d
```

### 3. Setup Python Environment
```bash
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
```

### 4. Configuration
Create the `.env` file from the example:
```bash
cp .env.example .env
```

### 5. Generate Data
Generate the synthetic datasets. **Note:** The generated data is stored in `data/` and is NOT pushed to GitHub (as per `.gitignore`). You must generate it locally.
```bash
python generate_data.py
```

### 6. Run the Pipeline
The entire analysis (Ingestion -> Cleaning -> Simulation) is orchestrated in the Jupyter Notebook:
```bash
jupyter notebook traffic_weather_analysis.ipynb
```

### 7. Launch Dashboard
To explore the results interactively:
```bash
streamlit run dashboard.py
```

## 📊 Key Insights
*   **Rain Threshold:** Traffic stability degrades significantly when rainfall exceeds **20mm/hr**.
*   **Risk Probability:** Heavy storms increase the probability of severe congestion by **~35%**.
*   **Factor Analysis:** Confirmed "Sever Weather" as a statistically distinct driver of traffic variance vs. normal "Rush Hour" volume.

## 📂 Project Structure
*   `generate_data.py`: Script to create the synthetic "Messy" datasets.
*   `traffic_weather_analysis.ipynb`: Main Jupyter Notebook for the ETL and analysis pipeline.
*   `dashboard.py`: Streamlit application code.
*   `plots/`: Generated analytical charts (Monte Carlo & Factor Analysis).
*   `screenshots/`: Evidence images of MinIO/HDFS infrastructure.
*   `config/`: Hadoop/HDFS XML configuration files.
*   `scripts/`: Docker entrypoint scripts for HDFS NameNode and DataNode initialization.

---
*Submitted for Big Data Course, Term 1, 2025.*
