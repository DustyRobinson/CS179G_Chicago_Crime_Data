# Analyzing 25 Years of Chicago Crime (2001–2026)
**End-to-End Distributed Data Pipeline, PySpark Analytics & Full-Stack Web Explorer**

An end-to-end big data engineering and analytics system built on **8.66 million+ Chicago Police Department incident records (2.3 GB)**. The pipeline ingests and cleans raw municipal data in **Apache Spark (PySpark)**, loads 33 pre-aggregated analytical tables into **MySQL**, and serves interactive visualizations through a **Flask + Chart.js** web application.

---

## Repository Structure

| Path | Phase | Description |
| :--- | :--- | :--- |
| [`Phase_1_Data_Cleaning/`](./Phase_1_Data_Cleaning) | **Data Engineering** | Explicit `StructType` schema enforcement, duplicate verification, sentinel imputation (`-1` / `UNKNOWN`), timestamp parsing, and Chicago spatial bound filtering (`98.83%` retention across `8,560,671` clean records). |
| [`Phase_2_Spark_Analysis/`](./Phase_2_Spark_Analysis) | **Distributed Analytics** | PySpark queries answering 12 empirical research questions (seasonal crime concentration, clearance rates, 2020 lockdowns/unrest, cannabis legalization, transit crime, and missing-data audits), multi-core execution benchmarks, and MySQL JDBC exports. |
| [`Phase_3_Web_Interface/web_interface/`](./Phase_3_Web_Interface/web_interface) | **Full-Stack Web App** | Python Flask backend (`app.py`), centralized metadata configuration (`data_config.py`), MySQL connector layer, and responsive HTML/CSS/Chart.js frontend rendering 33 dynamic tables and charts. |
| [`CS 179G_ Project_Crime_Data_Analytics.pdf`](./CS%20179G_%20Project_Crime_Data_Analytics.pdf) | **Final Report** | Complete combined technical report covering system architecture, Spark benchmarks, statistical synthesis, and web interface walkthrough. |

---

## System Architecture

```text
Raw CSV (2.3 GB, 8.66M rows)
        │
        ▼
Apache Spark / PySpark (Schema Enforcement, Cleaning, Aggregations)
        │
        ▼
MySQL Relational Storage (chicago_crime_db — 33 Summary Tables)
        │
        ▼
Flask Backend (app.py + data_config.py + mysql-connector-python)
        │
        ▼
Interactive Frontend (Jinja2 Templates + Chart.js + Responsive CSS)
