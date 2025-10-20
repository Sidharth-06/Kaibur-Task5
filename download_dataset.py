"""
Script to download the consumer complaint dataset from data.gov
"""

import pandas as pd
import requests
import json
from io import StringIO

print("Attempting to download Consumer Complaint Database...")

# Method 1: Try to download from the data.gov CKAN API
try:
    print("\n1. Trying data.gov API...")
    # Query the data.gov API for the consumer complaint database
    api_url = "https://catalog.data.gov/api/3/action/package_search"
    params = {
        'q': 'consumer complaint database',
        'rows': 1
    }
    
    response = requests.get(api_url, params=params, timeout=10)
    response.raise_for_status()
    
    data = response.json()
    
    if data['success'] and data['result']['results']:
        package = data['result']['results'][0]
        print(f"Found dataset: {package['title']}")
        
        # Get resources
        if 'resources' in package:
            for resource in package['resources']:
                if resource.get('format', '').upper() in ['CSV', 'JSON']:
                    download_url = resource.get('url')
                    print(f"Found resource: {resource.get('name')} ({resource.get('format')})")
                    print(f"Download URL: {download_url}")
                    
except Exception as e:
    print(f"Method 1 failed: {e}")

# Method 2: Download from data.gov using CKAN
try:
    print("\n2. Downloading from data.gov using CKAN API...")
    
    # Get the actual download URL from data.gov
    dataset_id = "consumer-complaint-database"
    ckan_url = f"https://catalog.data.gov/api/3/action/package_show?id={dataset_id}"
    
    response = requests.get(ckan_url, timeout=10)
    response.raise_for_status()
    
    data = response.json()
    
    if data['success']:
        package = data['result']
        print(f"Found dataset: {package['title']}")
        
        # Find CSV resource
        csv_url = None
        for resource in package.get('resources', []):
            if resource.get('format', '').upper() == 'CSV':
                csv_url = resource.get('url')
                print(f"Found resource: {resource.get('name')}")
                break
        
        if csv_url:
            print(f"Downloading from: {csv_url}")
            response = requests.get(csv_url, timeout=30)
            response.raise_for_status()
            
            # Save the file
            with open('consumer_complaints.csv', 'wb') as f:
                f.write(response.content)
            
            # Read and display info
            df = pd.read_csv('consumer_complaints.csv', nrows=5000)
            print(f"✓ Dataset downloaded successfully! Shape: {df.shape}")
            print(f"✓ Saved as: consumer_complaints.csv")
            print(f"\nDataset columns: {list(df.columns)}")
            
except Exception as e:
    print(f"Method 2 failed: {e}")

# Method 3: Create a sample dataset that mimics the structure
print("\n3. Creating a sample dataset...")
try:
    sample_data = {
        'Date received': pd.date_range('2020-01-01', periods=1000, freq='D').tolist() * 2,
        'Product': ['Credit reporting, repair, or other', 'Debt collection', 'Consumer Loan', 'Mortgage'] * 500,
        'Sub-product': ['Credit reporting', 'Third party debt collection', 'Auto Loan', 'Conventional fixed mortgage'] * 500,
        'Issue': ['Reporting wrong information', 'Attempted collection on paid account', 'High interest rates', 'Loan terms confusing'] * 500,
        'Consumer complaint narrative': [
            'Credit bureau did not respond to my dispute letter',
            'Debt collector calling repeatedly without permission',
            'Car loan interest rate is too high compared to others',
            'Mortgage payment incorrect and confusing terms',
            'Wrong information on credit report',
            'Debt collection agency violating harassment laws',
            'Personal loan application denied unfairly',
            'Home loan paperwork is very confusing',
        ] * 250,
        'Complaint ID': range(2000)
    }
    
    df_sample = pd.DataFrame(sample_data)
    df_sample.to_csv('consumer_complaints_sample.csv', index=False)
    print(f"✓ Sample dataset created! Shape: {df_sample.shape}")
    print(f"✓ Saved as: consumer_complaints_sample.csv")
    
except Exception as e:
    print(f"Sample dataset creation failed: {e}")

print("\n" + "="*70)
print("Dataset preparation complete!")
print("="*70)
