import pandas as pd
from pymongo import MongoClient
import os
from dotenv import load_dotenv
import numpy as np
import re

# Load environment variables
load_dotenv()

def clean_currency(x):
    """
    Clean currency strings: remove '$', ',', and convert to float.
    Returns None if the value is missing or invalid.
    """
    if pd.isna(x) or x == '':
        return None
    if isinstance(x, (int, float)):
        return float(x)
    try:
        return float(x.replace('$', '').replace(',', '').replace('(', '-').replace(')', ''))
    except ValueError:
        return None

def clean_list_field(x, delimiter=r'[,\s]+'):
    """
    Split a string into a list based on a delimiter (default: comma or space).
    Returns a list of strings or empty list if missing.
    """
    if pd.isna(x) or x == '':
        return []
    if isinstance(x, str):
        # Split by comma or space, filter out empty strings
        return [item for item in re.split(delimiter, x) if item]
    return [str(x)]

def parse_location(x):
    """
    Parse Location field which might be in format "Zip\n(Lat, Lon)".
    Returns a dict with Zip, Latitude, Longitude.
    """
    if pd.isna(x) or x == '':
        return {'Location Zip': None, 'Latitude': None, 'Longitude': None}
    
    # Extract Zip (digits at start)
    zip_match = re.search(r'^(\d{5}(?:-\d{4})?)', str(x))
    zip_code = zip_match.group(1) if zip_match else None
    
    # Extract Coordinates
    coord_match = re.search(r'\(([-+]?\d*\.\d+),\s*([-+]?\d*\.\d+)\)', str(x))
    lat = float(coord_match.group(1)) if coord_match else None
    lon = float(coord_match.group(2)) if coord_match else None
    
    return {'Location Zip': zip_code, 'Latitude': lat, 'Longitude': lon}

def run_etl():
    print("Starting ETL process...")
    
    # File path
    csv_file = 'PURCHASE ORDER DATA EXTRACT 2012-2015_0.csv'
    
    if not os.path.exists(csv_file):
        print(f"Error: File {csv_file} not found.")
        return

    # Read CSV
    # Using low_memory=False to suppress DtypeWarnings, or specify dtypes if known
    print(f"Reading {csv_file}...")
    df = pd.read_csv(csv_file, low_memory=False)
    
    print(f"Initial shape: {df.shape}")

    # --- Transformations ---
    print("Transforming data...")

    # 1. Date Conversions
    # Format appears to be MM/DD/YYYY based on '08/27/2013'
    date_cols = ['Creation Date', 'Purchase Date']
    for col in date_cols:
        print(f"Converting {col} to datetime...")
        df[col] = pd.to_datetime(df[col], format='%m/%d/%Y', errors='coerce')

    # 2. Currency Conversions
    price_cols = ['Unit Price', 'Total Price']
    for col in price_cols:
        print(f"Cleaning {col}...")
        df[col] = df[col].apply(clean_currency)

    # 3. Numeric Conversions (IDs and Codes)
    # Convert float IDs to nullable integers (Int64) to preserve NaNs but remove .0
    id_cols = [
        'Supplier Code', 
        'Normalized UNSPSC', 
        'Class', 
        'Family', 
        'Segment', 
        'Quantity'
    ]
    
    for col in id_cols:
        if col in df.columns:
            print(f"Converting {col} to numeric...")
            # First ensure it's numeric, coercing errors
            df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # For Quantity, we might want to keep as float if there are decimals
            # For IDs, usually they are integers. Let's check if Quantity has decimals.
            # If it's an ID, convert to Int64 (nullable int)
            if col != 'Quantity':
                df[col] = df[col].astype('Int64')

    # 4. Boolean Conversions
    if 'CalCard' in df.columns:
        print("Converting CalCard to boolean...")
        df['CalCard'] = df['CalCard'].map({'YES': True, 'NO': False, 'Yes': True, 'No': False})

    # 5. List Fields
    print("Processing list fields...")
    if 'Supplier Qualifications' in df.columns:
        df['Supplier Qualifications'] = df['Supplier Qualifications'].apply(lambda x: clean_list_field(x))
    
    if 'Classification Codes' in df.columns:
        df['Classification Codes'] = df['Classification Codes'].apply(lambda x: clean_list_field(x))

    # 6. Location Parsing
    if 'Location' in df.columns:
        print("Parsing Location field...")
        location_data = df['Location'].apply(parse_location).apply(pd.Series)
        df = pd.concat([df, location_data], axis=1)
        # Optional: Drop original Location column if not needed, but keeping it is safer
        # df.drop(columns=['Location'], inplace=True)

    # 7. String cleanup (optional but good practice)
    # Strip whitespace from string columns
    object_cols = df.select_dtypes(include=['object']).columns
    for col in object_cols:
        if col not in ['Supplier Qualifications', 'Classification Codes']: # Skip list columns
             df[col] = df[col].str.strip()

    # --- Loading to MongoDB ---
    print("Connecting to MongoDB...")
    
    mongo_user = os.getenv('MONGO_INITDB_ROOT_USERNAME')
    mongo_password = os.getenv('MONGO_INITDB_ROOT_PASSWORD')
    mongo_database = os.getenv('MONGO_INITDB_DATABASE')
    
    if not all([mongo_user, mongo_password, mongo_database]):
        # Fallback or error if env vars are missing
        print("Warning: MongoDB environment variables not fully set. Checking defaults or exiting.")
        # Assuming localhost default if not set, but better to rely on env
        if not mongo_database:
            mongo_database = 'penny_db' # Default name if not provided

    # Construct connection string
    mongo_host = os.getenv('MONGO_HOST', 'localhost')
    mongo_port = os.getenv('MONGO_PORT', '27017')
    
    if mongo_user and mongo_password:
        mongo_uri = f'mongodb://{mongo_user}:{mongo_password}@{mongo_host}:{mongo_port}/'
    else:
        mongo_uri = f'mongodb://{mongo_host}:{mongo_port}/'
        
    print(f"Connecting to MongoDB at {mongo_host}:{mongo_port}...")
    
    # Retry logic for connection
    max_retries = 5
    import time
    for attempt in range(max_retries):
        try:
            client = MongoClient(mongo_uri, serverSelectionTimeoutMS=5000)
            client.server_info() # Trigger connection check
            break
        except Exception as e:
            print(f"Connection attempt {attempt+1} failed: {e}")
            if attempt < max_retries - 1:
                time.sleep(5)
            else:
                raise e
                
    db = client[mongo_database]
    collection = db['purchase_orders_cleaned']

    # Drop existing collection to start fresh (optional, based on requirement)
    # print("Dropping existing collection...")
    # collection.drop()

    print("Converting DataFrame to dictionary...")
    # records = df.to_dict('records') # This converts NaNs to NaN (float), which Mongo accepts but null is better
    
    # Better approach for Mongo: Convert DataFrame to dict, then replace NaN with None
    # Or use json.loads(df.to_json(orient='records'))
    
    # Using a custom generator or simple replacement
    records = df.to_dict('records')
    
    # Clean up NaNs for MongoDB (Mongo prefers null over NaN)
    print("Cleaning up NaNs for MongoDB...")
    cleaned_records = []
    for record in records:
        new_record = {}
        for k, v in record.items():
            # Handle lists (from split columns) first to avoid pd.isna() array ambiguity
            if isinstance(v, list):
                new_record[k] = v
            elif pd.isna(v):
                new_record[k] = None
            elif isinstance(v, (np.int64, np.int32)):
                new_record[k] = int(v) # Convert numpy ints to python ints
            else:
                new_record[k] = v
        cleaned_records.append(new_record)

    print(f"Inserting {len(cleaned_records)} documents into MongoDB...")
    if cleaned_records:
        # Batch insert might be needed for very large datasets, but insert_many handles reasonable sizes
        # Splitting into chunks of 10000 just in case
        chunk_size = 10000
        for i in range(0, len(cleaned_records), chunk_size):
            chunk = cleaned_records[i:i + chunk_size]
            collection.insert_many(chunk)
            print(f"Inserted chunk {i} to {i + len(chunk)}")
            
    print("ETL process completed successfully.")
    print(f"Total documents in collection: {collection.count_documents({})}")

if __name__ == "__main__":
    run_etl()
