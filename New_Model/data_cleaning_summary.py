# Data Cleaning Summary - What's handled in data_preprocessing.py

"""
DATASET CLEANING OPERATIONS:

1. MISSING VALUE HANDLING:
   - process_name: fillna('unknown')
   - filename: fillna('')
   - file_path: fillna('')
   - dest_ip: fillna('')
   - url: fillna('')

2. DATA TYPE CONVERSIONS:
   - timestamp: pd.to_datetime() for proper datetime handling
   - bytes_transferred: np.log1p() transformation to handle large values
   - categorical encoding: LabelEncoder for event_type and process_name

3. FEATURE ENGINEERING:
   - hour_of_day: extracted from timestamp
   - day_of_week: extracted from timestamp  
   - is_work_hours: boolean flag for 8AM-6PM
   - time_window: 30-minute grouping windows
   - sequence_id: unique identifier for event sequences

4. DATA VALIDATION:
   - Skip sequences with <2 events
   - Handle empty strings and null values
   - Normalize boolean flags (0/1)
   - Log transform for skewed numerical data

5. SEQUENCE PREPARATION:
   - Group events by IP and time windows
   - Create sliding windows of length 10
   - Pad/truncate to fixed 100-dimension vectors
   - Sort by timestamp within sequences
"""

def additional_cleaning_if_needed():
    """Additional cleaning operations that could be added"""
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['event_id'])
    
    # Handle outliers in bytes_transferred
    Q1 = df['bytes_transferred'].quantile(0.25)
    Q3 = df['bytes_transferred'].quantile(0.75)
    IQR = Q3 - Q1
    df = df[~((df['bytes_transferred'] < (Q1 - 1.5 * IQR)) | 
              (df['bytes_transferred'] > (Q3 + 1.5 * IQR)))]
    
    # Standardize text fields
    df['process_name'] = df['process_name'].str.lower().str.strip()
    df['event_type'] = df['event_type'].str.lower().str.strip()
    
    # Validate IP addresses
    df = df[df['employee_ip'].str.match(r'^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$')]
    
    return df