import os
import sys
import sqlite3
import pandas as pd

def convert_int(value):
    sval = str(value)
    if sval.isdigit():
        return int(sval)
    elif sval == "0E-10":
        return int(0)
    elif sval == "" or sval.lower() == "nan":
        return None
    else:
        sys.exit(f"Non-numeric value '{sval}' found in a column where INTEGER is expected.")

def convert_float(value):
    sval = str(value)
    if sval == "" or sval.lower() == "nan":
        return None
    elif sval == "0E-10":
        return float(0)
    else:
        try:
            return float(sval)
        except ValueError:
            sys.exit(f"Non-numeric value '{sval}' found in a column where REAL is expected.")

# Configuration
if len(sys.argv) < 3:
    print("This utility imports data from a collection of CSV files into a SQLite database.")
    print("It accepts two required parameters, and one optional parameter:")
    print("* [required] A path to the directory where the CSV files are stored")
    print("* [required] A path to the SQLite database that is to receive the data")
    print("* [optional] A path to the file where column data type specifications are stored")
    print("Please see the README file for more information.")
    sys.exit("Thank you for using bulk-csv2sqlite.")

FOLDER_PATH = sys.argv[1]           # Change to your folder path
DB_PATH = sys.argv[2]               # SQLite database file name

if not os.path.isdir(FOLDER_PATH):
    sys.exit(f"'{FOLDER_PATH}' is not a valid folder path. Please specify a path to the folder where the input files are stored.")

if not os.path.isfile(DB_PATH):
    sys.exit(f"'{DB_PATH}' is not a valid database file. Please specify a path to the database that is to receive the data.")

conn = sqlite3.connect(DB_PATH)
ct_spec = (len(sys.argv) > 3)
col_dtypes1 = dict()
col_dtypes2 = dict()
col_converters = dict()
data_cleanse = False

if ct_spec:
    ct_file_path = sys.argv[3]
    print("Processing column types specification file: " + ct_file_path)

    if not os.path.isfile(ct_file_path):
        sys.exit(f"'{ct_file_path}' is not a valid file path. Please specify a path to the file where data type specifications are stored.")

    df1 = pd.read_csv(ct_file_path, header=None)
    data_types = {"TEXT": "str", "INTEGER": "int", "REAL": "float"}

    for index, row in df1.iterrows():
        if len(row) != 2 or not type(row[0]) is str or not type(row[1]) is str:
            sys.exit(f"Improperly formed row at line {index + 1} in the column types file.")

        col1 = row[0].strip().lower()
        type1 = row[1].strip().upper()

        if not type1 in data_types.keys():
            sys.exit(f"'{row[1]}' is not a valid data type for column '{row[0]}'")

        if data_types[type1] == "int":
            col_converters[col1] = convert_int
            data_cleanse = True
        elif data_types[type1] == "float":
            col_converters[col1] = convert_float
            data_cleanse = True
        else:
            col_dtypes1[col1] = data_types[type1]

        col_dtypes2[col1] = data_types[type1]

    if len(col_dtypes2) < 1:
        sys.exit("No valid column type specifications found.")

    print("Specified column data types: " + str(col_dtypes2))

csv_files = [f for f in os.listdir(FOLDER_PATH) if f.endswith('.csv')]
col_types = dict()
default_data_type = "str"

for file in csv_files:
    file_parts = os.path.splitext(file)
    table_name = file_parts[0]
    file_path = os.path.join(FOLDER_PATH, file)

    print(f"Importing file {file} into table '{table_name}'")

    if ct_spec:
        # Specify column types
        col_types.clear()

        if data_cleanse:
            # Cleanse the data using converters
            df = pd.read_csv(file_path, dtype=col_dtypes1, converters=col_converters, low_memory=False)
        else:
            df = pd.read_csv(file_path, dtype=col_dtypes1, low_memory=False)

        for col_name in df.columns:
            if col_name.lower() in col_dtypes2.keys():
                col_types[col_name] = col_dtypes2[col_name.lower()]
            else:
                col_types[col_name] = default_data_type

        print(f"Column data types for table {table_name}: " + str(col_types))

        # Use transactions for speed; to_sql uses executemany internally
        df.to_sql(table_name, conn, if_exists='replace', index=False, dtype=col_types)
    else:
        # Do not specify column types
        df = pd.read_csv(file_path, low_memory=False)
        df.to_sql(table_name, conn, if_exists='replace', index=False)

    print(f"Imported {file} into table '{table_name}'")

conn.close()