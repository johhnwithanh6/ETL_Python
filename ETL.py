from cleaner import  DataCleaner
from importer import  Importer
import importer 

def runner():
    importing= Importer()
    
    df_materials=importing.import_csv(file_path)
    df_suppliers=importing.import_csv(file_path)
    df_inventory=importing.import_csv(file_path)
    materials_cleaner= DataCleaner(df_materials)
    suppliers_cleaner= DataCleaner(df_suppliers)
    inventory_cleaner= DataCleaner(df_inventory)

  


    
   
    materials_cleaner.trim_columns()
    materials_cleaner.trim_specific_col("material_id")
    materials_cleaner.normalize_units("unit")
    materials_cleaner.to_datetime("updated_at")
    materials_cleaner.is_notna("material_id")
    materials_cleaner.mark_dup_col("material_id")
    quaratined = materials_cleaner.get_quaratined_df()
    cleaned= materials_cleaner.get_cleaned_df()
    print("Quarantined DataFrame:")
    print(quaratined)
    print("Cleaned DataFrame:")
    print(cleaned)


    suppliers_cleaner.trim_columns()
    suppliers_cleaner.trim_specific_col("supplier_id")
    suppliers_cleaner.is_notna("supplier_id")
    suppliers_cleaner.mark_dup_col("supplier_id")
    quaratined_suppliers = suppliers_cleaner.get_quaratined_df()
    cleaned_suppliers= suppliers_cleaner.get_cleaned_df()
    print("Quarantined Suppliers DataFrame:")
    print(quaratined_suppliers)
    print("Cleaned Suppliers DataFrame:")
    print(cleaned_suppliers)

    inventory_cleaner.trim_columns()
    inventory_cleaner.trim_specific_col("lot_id")
    inventory_cleaner.normalize_units("unit")
    inventory_cleaner.to_datetime("received_date")
    inventory_cleaner.to_datetime("expiry_date")
    inventory_cleaner.to_numeric("quantity")
    inventory_cleaner.is_positive("quantity")
    inventory_cleaner.is_notna("quantity")
    inventory_cleaner.mark_dup_col("lot_id")
    quaratined_inventory = inventory_cleaner.get_quaratined_df()
    cleaned_inventory= inventory_cleaner.get_cleaned_df()
    print("Quarantined Inventory DataFrame:")
    print(quaratined_inventory)
    print("Cleaned Inventory DataFrame:")
    print(cleaned_inventory)






runner()