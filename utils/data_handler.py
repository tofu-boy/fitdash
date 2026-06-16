import pandas as pd
import os


def create_body_metrics_csv(path_to_csv):
    """
    Creates a CSV file with body metrics data.

    Args:
        path_to_csv (str): The path where the CSV file will be created.
    """
    data = [
        ['weight kg', 'bicep inches', 'chest inches', 'quad inches', 'stomach caliper mm', 'hip calliper mm'],
        [76.0, None, None, None, None, None] # Replace None with actual values if available
    ]

    df = pd.DataFrame(data[1:], columns=data[0])
    df.to_csv(path_to_csv, index=False)


def load_body_metrics_as_dataframe(path_to_csv='data/body_metrics.csv'):
    """
    Loads body metrics data from a CSV file into a pandas DataFrame.

    Args:
        path_to_csv (str): The path to the CSV file.
    """
    if not os.path.exists(path_to_csv):
        create_body_metrics_csv(path_to_csv)

    df = pd.read_csv(path_to_csv)
    return df

def add_body_metrics(path_to_csv='data/body_metrics.csv', weight_kg=None, bicep_inches=None, chest_inches=None, quad_inches=None, stomach_caliper_mm=None, hip_caliper_mm=None):
    """
    Adds a new row of body metrics data to the CSV file.

    Args:
        path_to_csv (str): The path to the CSV file.
        weight_kg (float): Weight in kilograms.
        bicep_inches (float): Bicep measurement in inches.
        chest_inches (float): Chest measurement in inches.
        quad_inches (float): Quad measurement in inches.
        stomach_caliper_mm (float): Stomach caliper measurement in millimeters.
        hip_caliper_mm (float): Hip caliper measurement in millimeters.
    """
    new_data = {
        'weight kg': weight_kg,
        'bicep inches': bicep_inches,
        'chest inches': chest_inches,
        'quad inches': quad_inches,
        'stomach caliper mm': stomach_caliper_mm,
        'hip calliper mm': hip_caliper_mm
    }

    df = pd.read_csv(path_to_csv)
    df.loc[len(df)] = new_data
    df.to_csv(path_to_csv, index=False)

if __name__ == "__main__":
    if not os.path.exists('data/body_metrics.csv'):
        create_body_metrics_csv('data/body_metrics.csv')
