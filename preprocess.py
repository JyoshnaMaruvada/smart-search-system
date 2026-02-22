import pandas as pd
import re

def clean_text(text):
    # Convert to string
    text = str(text)
    
    # Lowercase
    text = text.lower()
    
    # Remove special characters
    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)
    
    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text).strip()
    
    return text


def load_and_clean_data(file_path):
    # Load dataset
    df = pd.read_csv(file_path)

    # Fill missing values
    df['jobtitle'] = df['jobtitle'].fillna('')
    df['location'] = df['location'].fillna('')

    # Clean columns
    df['jobtitle'] = df['jobtitle'].apply(clean_text)
    df['location'] = df['location'].apply(clean_text)

    # 🔥 IMPORTANT: Use only jobtitle for better suggestions
    df['search_query'] = df['jobtitle']

    # Remove empty rows
    df = df[df['search_query'].str.strip() != ""]

    # Remove duplicates
    df = df.drop_duplicates(subset=['search_query'])

    # Reset index
    df = df.reset_index(drop=True)

    return df