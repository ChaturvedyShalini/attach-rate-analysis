import pandas as pd

file_path = 'D:/zooper/jumbo_attach.xlsx.xls'
try:
    df = pd.read_excel(file_path)
    print("Excel file loaded successfully.")
    print("First 5 rows of the DataFrame:")
    print(df.head())
    print("\nDataFrame Info:")
    df.info()
except Exception as e:
    print(f"Error loading Excel file: {e}")
    print("Attempting to load as .xls file...")
    try:
        df = pd.read_excel(file_path, engine='xlrd')
        print("Excel file loaded successfully using 'xlrd' engine.")
        print("First 5 rows of the DataFrame:")
        print(df.head())
        print("\nDataFrame Info:")
        df.info()
    except Exception as e_xls:
        print(f"Error loading Excel file as .xls: {e_xls}")
        print("Could not load the Excel file. Please check the file format and integrity.")