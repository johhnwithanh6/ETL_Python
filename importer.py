import pandas as pd
import json

class Importer:
    """
    Class for importing various file types into Pandas DataFrames. 
    """ 

    def __init__(self):
        self=self

    
    def import_csv(self, file):
        """
         Imports a CSV file from provided file path 
         Args:
                file (str): The file path 
          Returns: 
                A Pandas DataFrame with the data from the file 
         """
        try:
            df = pd.read_csv( file)
            return df
        except FileNotFoundError:
            print("File not found")
        except Exception as e:
            print(f"An error occurred: {e}")
        return None

    def import_json(self, file):
        """
        Imports a JSON file from provided file path 
            Args:
                file (str): The file path to the JSON file
            Returns: 
                A Pandas DataFrame with the data from the file 
        """
        try:
            with open("data.json", "r") as file:
                data = json.load(file)
            df = pd.DataFrame(data)
            return df
        except FileNotFoundError:
            print("File was not found")
        except json.JSONDecodeError as e:
            print(f"Invalid JSON format: {e}")
        except Exception as e:
            print(f"An error occurred: {e}")
    
    def import_excel(self,file):
        """
        Imports a Excel file from provided file path 
            Args:
                file (str): The file path 
            Returns: 
                A Pandas DataFrame with the data from the file 
        """
        try:
            df = pd.read_excel(file)
            return df
        except FileNotFoundError:
            print("File was not found")
        except Exception as e:
            print(f"An error occurred: {e}")
    
    def import_parquet(self,file):
        """
        Imports a Parquet file from provided file path 
            Args:
                file (str): The file path 
            Returns: 
                A Pandas DataFrame with the data from the file 
        """
        try:
            df = pd.read_parquet(file)
            return df
        except FileNotFoundError:
            print("File was not found")
        except Exception as e:
            print(f"An error occurred: {e}")