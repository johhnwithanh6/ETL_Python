import pandas as pd



class DataCleaner:
    """
    Class for cleaning the data in a specified DataFrame. 
    """ 

    def __init__(self, df):
        """
        Takes in a Panda DataFrame and initializes the class adding a column for rejection reasons
            Args:
                df (pandas.DataFrame): with the date that will be cleaned
        """
        self.df = df.copy()
        self.df["rejection_reason"] = ""
        
    def normalize_units(self):
        """
        Normalizes the inputted columns with units to standard lowercase format on the DataFrame in the class 
        """
        unitMap = {  'KG': 'kg',  
        'kilograms': 'kg',
        'KILOGRAMS': 'kg',
        'L': 'L',
        'liters': 'L',
        'LITERS': 'L',
        'pounds': 'lb',
        'POUNDS' : 'lb',
        'LB':'lb'
           }
        self.df["unit"] = self.df["unit"].replace(unitMap)
    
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
            
            dup_mask=self.df.duplicated(subset=[col_name], keep="first" )
            self.df.loc[
                dup_mask, "reject_reason"] += ("Duplicate row in " + col_name)
    
    def trim_specific_col(self,col_name):
        self.df[col_name] =  self.df[col_name].str.strip()

    def to_datetime(self, col_name):
        self.df[col_name] = pd.to_datetime(
        self.df[col_name], errors="coerce")
   
    def to_numeric(self, col_name):
        self.df[col_name] = pd.to_numeric(
        self.df[col_name], errors="coerce")
    
    def is_notna(self, col_name):
        na_value = self.df[col_name].isna() 
        self.df.loc[na_value, "rejection_reason"] += "Value not present"

    def is_positive(self, col_name):
        negative_value = self.df[col_name] < 0
        self.df.loc[negative_value, "reject_reason"] += "Value was negative"
    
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
        return  df_cleaned

    
        
            



        
    
    
    



materials = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/materials.csv")
suppliers = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/suppliers.csv")
inventory = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/inventory.csv")

materialsCleaned = materials.copy()
suppliersCleaned = suppliers.copy()
inventoryCleaned = inventory.copy()



materialsCleaned.columns = materialsCleaned.columns.str.strip()
suppliersCleaned.columns = suppliersCleaned.columns.str.strip()
inventoryCleaned.columns = inventoryCleaned.columns.str.strip()

print("Materials Columns after cleaning: ", list(materialsCleaned.columns))
print("Suppliers Columns after cleaning: ", list(suppliersCleaned.columns))
print("Inventory Columns after cleaning: ", list(inventoryCleaned.columns))

unitMap = {
    'KG': 'kg',
    'kilograms': 'kg',
    'L': 'L',
    'liters': 'L',
    'LITERS': 'L',
    'KILOGRAMS': 'kg'
}

materialsCleaned["unit"] = materialsCleaned["unit"].replace(unitMap)
inventoryCleaned["unit"] = inventoryCleaned["unit"].replace(unitMap)


materialsCleaned["material_id"] = materialsCleaned["material_id"].str.strip()
suppliersCleaned["supplier_id"] = suppliersCleaned["supplier_id"].str.strip()
inventoryCleaned["lot_id"] = inventoryCleaned["lot_id"].str.strip()
inventoryCleaned["material_id"] = inventoryCleaned["material_id"].str.strip()

materialsCleaned.drop_duplicates (subset=["material_id"], keep="first", inplace=True)
suppliersCleaned.drop_duplicates (subset=["supplier_id"], keep="first", inplace=True)
inventoryCleaned.drop_duplicates (subset=["lot_id"], keep="first", inplace=True)


inventoryCleaned["quantity"] = pd.to_numeric(
    inventoryCleaned["quantity"], errors="coerce"
)

nullMask = inventoryCleaned.isna().any(axis=1)
nullRows = inventoryCleaned[nullMask].copy()
inventoryCleaned = inventoryCleaned[~nullMask].copy()

nullMask = materialsCleaned.isna().any(axis=1)
nullRows = materialsCleaned[nullMask].copy()
materialsCleaned = materialsCleaned[~nullMask].copy()



materialsCleaned["updated_at"] = pd.to_datetime(
    materialsCleaned["updated_at"], errors="coerce"
)
inventoryCleaned["received_date"] = pd.to_datetime(
    inventoryCleaned["received_date"], errors="coerce"
)

inventoryCleaned["expiry_date"] = pd.to_datetime(
    inventoryCleaned["expiry_date"], errors="coerce"
)
invalidDates = materialsCleaned[materialsCleaned["updated_at"].isna()]
invalidReceivedDates = inventoryCleaned[inventoryCleaned["received_date"].isna()]

                                

print (materialsCleaned.to_string())
print (suppliersCleaned.to_string())
print (inventoryCleaned.to_string())




materials = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/materials.csv")
suppliers = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/suppliers.csv")
inventory = pd.read_csv("/Users/Desmond/Vs_code_playground/pratice_assessment/inventory.csv")

materialsRowNum= len(materials)
suppliersRowNum= len(suppliers)
inventoryRowNum= len(inventory)
print("Materials Row Number: ", materialsRowNum)
print("Suppliers Row Number: ", suppliersRowNum)
print("Inventory Row Number: ", inventoryRowNum)

materialsColumns = list(materials.columns)
suppliersColumns = list(suppliers.columns)
inventoryColumns = list(inventory.columns)
print("Materials Columns: ", materialsColumns)
print("Suppliers Columns: ", suppliersColumns)
print("Inventory Columns: ", inventoryColumns)

materialsDup = materials[materials.duplicated()]
suppliersDup = suppliers[suppliers.duplicated()]
inventoryDup = inventory[inventory.duplicated()]
print("Materials Duplicates: ", len(materialsDup))
print("Suppliers Duplicates: ", len(suppliersDup))
print("Inventory Duplicates: ", len(inventoryDup))
print("Null Values in Materials: ", materials.isnull().sum())
print("Null Values in Suppliers: ", suppliers.isnull().sum())
print("Null Values in Inventory: ", inventory.isnull().sum())

print(materials.head())
print(suppliers.head())
print(inventory.head())

print(materials.dtypes)
print(suppliers.dtypes)
print(inventory.dtypes)

print("Duplicate id's in Materials: ", materials[materials.duplicated(subset=["material_id"], keep=False)])
print("Duplicate id's in Suppliers: ", suppliers[suppliers.duplicated(subset=["supplier_id"], keep=False)])
print("Duplicate id's in Inventory: ", inventory[inventory.duplicated(subset=["lot_id"], keep=False)])
