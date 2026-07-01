import pandas as pd

def validate_csv(file):
    if not file.name.endswith(".csv"):
        return "Only .csv files are allowed."
    
    try:
        df = pd.read_csv(file)
    except Exception as e:
        return f"cannot read CSV: {str(e)}"
    if df.empty:
        return "CSV file is empty"
    if len(df.columns) == 0:
        return "CSV has no columns."
    file.seek(0)
    return None