import pandas as pd

class DataCleaner:  
    """
    Class for cleaning the data in a specified DataFrame. 
    """ 

    def __init__(self, df:pd.DataFrame):
        """
        Takes in a Panda DataFrame and initializes the class adding a column for rejection reasons
            Args:
                df (pandas.DataFrame): with the date that will be cleaned
        """
        self.df= df.copy()
        self.df["rejection_reason"] = ""

        
        
    def normalize_units(self, col:str):
        """
        Normalizes the inputted columns with units to standard lowercase format on the DataFrame in the class 
        """
        unitMap = {  'KG': 'kg',  
        'kilograms': 'kg',
        'KILOGRAMS': 'kg',
        'L': 'l',
        'liters': 'l',
        'LITERS': 'l',
        'pounds': 'lb',
        'POUNDS' : 'lb',
        'LB':'lb'
           }
        self.df[col] = self.df[col].replace(unitMap)

    def trim_columns(self):
        """
        Trims the whitespace from the  column names
        """
        self.df.columns = self.df.columns.str.strip()
    
    def trim_specific_col(self,col_name):
        """
        Trims the whitepace from the specified column that was inputted
            Args:
                col_name (str): The name of the colium where you want to trim the whitespace 
        """
        self.df[col_name] =  self.df[col_name].str.strip()

    def mark_dup_col(self,col_name):
        """
        Marks the rows with the duplicats in the column provided
            Args:
                col_name (str): The name of the column that will be checked for duplicates 
        """
        dup_mask=self.df.duplicated(subset=[col_name], keep="first" )
        self.df.loc[
                dup_mask, "rejection_reason"] += (" Duplicate row in " + col_name)
    
    def trim_specific_col(self,col_name):
        """
        Trims the whitespace in the column that is provoided
            Args:
                col_name (str): The name of the column that will be trimmed
        """
        self.df[col_name] =  self.df[col_name].str.strip()

    def to_datetime(self, col_name):
        """
        Converts the column to datetime format
            Args:
                col_name (str): The name of the column to be converted
        """
        self.df[col_name] = pd.to_datetime(
        self.df[col_name], errors="coerce")
   
    def to_numeric(self, col_name):
        """
        Converts the column to numeric format
            Args:
                col_name (str): The name of the column to be converted to numeric 
        """
        self.df[col_name] = pd.to_numeric(
        self.df[col_name], errors="coerce")
    
    def is_notna(self, col_name):
        """
        Marks the rows with NaT values in the rejection reason column
            Args:
                col_name (str): The name of the column that will be checked for NaT
        """
        na_value = self.df[col_name].isna() 
        self.df.loc[na_value, "rejection_reason"] += " Value not present: " + col_name

    def is_positive(self, col_name):
        """
        Marks the rows with negative values in the rejection reason column 
            Args:
                col_name (str): The name of the column that will be checked for negative values
        """
        negative_value = self.df[col_name] < 0
        self.df.loc[negative_value, "rejection_reason"] += " Value was negative: " + col_name
    
    def get_quaratined_df(self):
        """
        This gets a DataFrame of the quaratined data that has a particular rejection reason marked off
            Returns: 
                A pandas DataFrame with the quaratined data
        """
        df_quaratine= self.df[self.df["rejection_reason"] != ""].copy()
        return  df_quaratine

    def get_cleaned_df(self):
        """
        This returns the clened data in a DataFrame
            Returns: 
                A pandas DataFrame with the cleaned data
        """
        df_cleaned= self.df[self.df["rejection_reason"] == ""].copy()
        df_cleaned.drop(columns=["rejection_reason"], inplace=True)
        return df_cleaned

    