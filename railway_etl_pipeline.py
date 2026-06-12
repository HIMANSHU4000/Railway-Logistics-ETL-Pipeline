#!/usr/bin/env python
# coding: utf-8

# In[2]:


import mysql.connector

try:
    # 1. Attempt to connect to your local MySQL server
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1845437187",  # <-- CHANGE THIS TO YOUR ACTUAL MYSQL PASSWORD
        database="railway_logistics_db"
    )

    # 2. Create a cursor to execute SQL commands from Python
    cursor = db_connection.cursor()

    # 3. Test the connection by fetching our target train data
    cursor.execute("SELECT * FROM trains;")
    train_data = cursor.fetchall()

    # 4. Print the success message
    print("\n✅ Database Connection Successful!")
    print(f"🚄 Target Train Loaded: {train_data[0][1]} (Train No. {train_data[0][0]})\n")

except mysql.connector.Error as err:
    print(f"\n❌ Database Connection Failed: {err}\n")


# In[14]:


import pandas as pd
from datetime import datetime

# --- 1. EXTRACT PHASE ---
def extract_live_data(train_number):
    print("📡 Extracting live JSON tracking data...")
    tracking_date = datetime.now().strftime('%Y-%m-%d')

    # Simulating a messy API response for the ASR-NDLS route
    mock_api_response = [
        {"station": "JUC - Jalandhar City", "scheduled": "07:30", "actual": "08:10"},
        {"station": "LDH - Ludhiana Jn", "scheduled": "08:30", "actual": "09:00"},
        {"station": "UMB - Ambala Cantt", "scheduled": "10:15", "actual": "10:35"},
        {"station": "NDLS - New Delhi", "scheduled": "13:30", "actual": "13:40"}
    ]
    return tracking_date, mock_api_response

# --- 2. TRANSFORM PHASE ---
def transform_data(train_number, tracking_date, raw_data):
    print("⚙️ Transforming raw data using Pandas...")
    cleaned_records = []

    for stop in raw_data:
        # Convert string times to calculate the exact delay
        sched_time = datetime.strptime(stop["scheduled"], "%H:%M")
        act_time = datetime.strptime(stop["actual"], "%H:%M")

        # Math to find delay in minutes
        delay_mins = int((act_time - sched_time).total_seconds() / 60)

        # Categorize the train's status
        status_label = "On Time" if delay_mins <= 5 else "Delayed"

        # Build the clean, database-ready row
        cleaned_records.append({
            "train_number": train_number,
            "tracking_date": tracking_date,
            "current_station": stop["station"],
            "scheduled_arrival": stop["scheduled"] + ":00", # Adding seconds for MySQL
            "actual_arrival": stop["actual"] + ":00",
            "delay_minutes": delay_mins,
            "status": status_label
        })

    # Convert into a beautiful Pandas DataFrame
    return pd.DataFrame(cleaned_records)

# --- 3. RUN THE PIPELINE ---
target_train = 12498
date, raw_json = extract_live_data(target_train)
clean_df = transform_data(target_train, date, raw_json)

# Display the final transformed data
print("\n✨ Data successfully cleaned and formatted!")
clean_df


# In[17]:


# --- 4. LOAD PHASE (Pushing to MySQL) ---
print("💾 Loading data into MySQL database...")

try:
    # 1. Re-establish the database connection
    db_connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="1845437187",  # <-- CHANGE THIS TO YOUR ACTUAL PASSWORD
        database="railway_logistics_db"
    )
    cursor = db_connection.cursor()

    # 2. Prepare the exact SQL INSERT command
    insert_query = """
    INSERT INTO delay_logs (train_number, tracking_date, current_station, scheduled_arrival, actual_arrival, delay_minutes, status)
    VALUES (%s, %s, %s, %s, %s, %s, %s)
    """

    # 3. Convert our clean Pandas DataFrame into a format MySQL understands (a list of tuples)
    data_to_insert = []
    for index, row in clean_df.iterrows():
        data_to_insert.append((
            row['train_number'], 
            row['tracking_date'], 
            row['current_station'], 
            row['scheduled_arrival'], 
            row['actual_arrival'], 
            row['delay_minutes'], 
            row['status']
        ))

    # 4. Execute the bulk insert and COMMIT (save) the changes
    cursor.executemany(insert_query, data_to_insert)
    db_connection.commit() 

    print(f"✅ Pipeline Complete! {cursor.rowcount} rows securely loaded into the 'delay_logs' table.")

except mysql.connector.Error as err:
    print(f"❌ Database Error: {err}")

finally:
    # 5. Always securely close the connection when the script finishes
    if 'db_connection' in locals() and db_connection.is_connected():
        cursor.close()
        db_connection.close()
        print("🔒 Database connection securely closed.")


# In[ ]:





# In[ ]:




