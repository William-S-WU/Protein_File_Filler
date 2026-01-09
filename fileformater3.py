import pandas as pd
import os

directory = os.getcwd()  # Working directory
print("Working Directory:", directory)

def process_files(directory):
    #directory = os.path.join(directory, "Staging")
    for filename in os.listdir(directory):
        if filename.lower().endswith((".xlsx")):  # Accept both CSV and XLSX files
            print(f"Processing: {filename}")
            
            file_path = os.path.join(directory, filename)
            print("filepath is:", file_path)
            return(file_path, filename)
        
file_path, filename = process_files(directory)
sheet_name = 'Protein Batches'  # Replace with your sheet name if it's different
group_column = 'Protein'  # Replace with the actual column name containing the headers and Batch entries

# Load the Excel file into a DataFrame
df = pd.read_excel(file_path, sheet_name=sheet_name)
print(df)
# Identify rows that are group headers (not starting with "Batch")
is_group_header = ~df[group_column].str.startswith('     Batch', na=False)
print(is_group_header)


value_of_header = [None] * len(df.columns)
for i in range(len(is_group_header)):
    if is_group_header[i] == 1:
        h = 0
        print("this event occured h")
        for column in df.columns:
            value_of_header[h] = df.loc[i, column]
            h += 1
    else:
        j = 0
        print("this event occured j")
        for column in df.columns:
            value_of_header[j] = df.loc[i-1, column]
            
            if pd.isna(df.loc[i, column]) and column != "Batch Report" and column != "r2p2 ID" and column != "r2p2 ID": # or df.loc[i, column] == "NaN": #or df.loc[i, column] == [] 
                df.loc[i, column] = df.loc[i-1, column]
                print("this event occured 2")
                
            j += 1
output_file_path = 'filled_file.xlsx'  # The output file path where you want to save the filled data
df.to_excel(output_file_path, sheet_name=sheet_name, index=False)

print(f"Data has been forward filled within groups and saved to {output_file_path}.")
