# 🚂 Railway Logistics Real-Time ETL Pipeline

## Project Overview
An automated, end-to-end data engineering pipeline designed to track real-time transit logistics along the Northern Railway Corridor. This system extracts live train tracking data, transforms it using Python, securely loads it into a relational database, and visualizes route efficiency through an interactive Power BI dashboard.

## Technology Stack
* **Data Extraction & Transformation:** Python, Pandas, Datetime
* **Database Storage & Architecture:** MySQL (Relational Modeling, Foreign Keys)
* **Data Visualization & Analytics:** Power BI (DAX, Dynamic Slicers, Field Parameters)
* **Workflow Automation:** Windows Task Scheduler, Virtual Environments (`venv`)

## Pipeline Architecture
1. **Extract:** A Python script simulates live API calls to fetch transit data (Scheduled vs. Actual arrival times) for multiple active trains.
2. **Transform:** Pandas cleans the JSON response, handles data typing, and calculates real-time delay minutes dynamically.
3. **Load:** The cleaned dataframe is pushed to a local MySQL instance via `mysql-connector-python`, utilizing strict primary/foreign key constraints to ensure data integrity across the master `trains` table and the `delay_logs` time-series table.
4. **Automate:** The Python execution is containerized in a virtual environment and fully automated via Windows Task Scheduler for zero-touch updates.
5. **Visualize:** A dark-mode Power BI dashboard directly queries the MySQL database to provide real-time metrics on maximum delays, average delays, and route efficiency.

## Dashboard Highlights
* **Dynamic Slicing:** Users can isolate analytics for specific trains (e.g., Shatabdi Express, Shan-e-Punjab Express) via an integrated dropdown menu.
* **Automated Data Sync:** The visualization layer updates seamlessly as the background Python script injects new transit logs into the database.

![Dashboard Preview](dashboard_hero.png)

---
Developed by Himanshu 
