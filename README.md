# Project Title

bulk-csv2sqlite: imports data in bulk from a collection of CSV files into a SQLite database

## Description

This utility can import the data from a large number of CSV files quickly, and enables the user to control the data types of the columns in the resulting tables. It does not define primary or foreign keys, or indexes. You may create indexes for the tables as needed using the sqlite-utils create-index command. See the sqlite-utils  [command line interface reference](https://sqlite-utils.datasette.io/en/stable/cli-reference.html) for more information.

## Getting Started

### Dependencies

* Python 3.13 or higher
* pandas package
* sqlite3 package

### Installing

* This program is available on [GitHub](https://github.com/MichaelC123123/bulk-csv2sqlite).
* Install the latest production version of [python](https://www.python.org/downloads/).
* Install [pandas](https://www.pythoncentral.io/how-to-install-pandas-in-python/).
* SQLite3 is included with Python by default from version 2.5 onwards, so you typically don't need to install it separately.
* All the source code for the utility is in bulk-csv2sqlite.py. Download the file to your local file system.
* Update the PATH environment variable so that it includes the paths to the python interpreter, python scripts, and python launcher. In windows, for example, it would appear (in part) as follows:
```
C:\Python\Python313\Scripts\;C:\Python\Python313\;C:\Users\John\AppData\Local\Programs\Python\Launcher\
```

### Configuration

All the data files to be imported must be in the same directory. The utility only imports data from CSV formatted files with the .csv suffix. It ignores all other files in the directory. For each CSV file, the utility creates a table whose name is the file name without the suffix. The first line in each file must provide headers, which become the column names in the table. If you wish to specify data types for the columns, you must create another CSV file in another location with the following format:
```
<column name>,<data type>
```
The data type must be one of the following: TEXT, INTEGER, REAL. There is no header line. The utility matches the column names to the column names in the data files in a case-insensitive comparison. The data type specification is also case-insensitive. It is assumed that columns in different tables with the same name also have the same data type. Following is an example:
```
customer_id,integer
latitude,real
longitude,real
year,integer
zip_code,text
```
You may specify data types only for the columns where you wish to ensure that the resulting data will have the desired type. For all other columns, the utility will determine the correct data type by examining the data. If you do not provide the third parameter to the program, as described below, it will automatically detect the data types for all of the columns.

When the specified data type is INTEGER or REAL, the utility replaces empty strings and NaN values with null, and replaces "0E-10" with zero.

### Executing the program

The program requires two parameters, and accepts a third, optional parameter:

* [required] A path to the directory where the CSV files are stored
* [required] A path to the SQLite database that is to receive the data
* [optional] A path to the file where column data type specifications are stored

Navigate to the directory where bulk-csv2sqlite.py is stored. Run the program from the command line with the desired parameters as follows:
```
python bulk-csv2sqlite.py <path to folder with CSV files> <path to SQLite database> <path to data type spec file>
```
In windows, for example, the command might be as follows:
```
python bulk-csv2sqlite.py D:\my_project\input-data D:\my_project\my_database.db D:\my_project\column_data_types.csv
```

## Help

If you run the program with no parameters, it prints information about the parameters.
```
python bulk-csv2sqlite.py
```
Do you have any suggestions for improving this utility? Please contact the author at the email address shown below.

## Authors

Michael Cohen  
Email:  mc6d63 (AT) proton.me

## Version History

* 0.1.0
    * Initial Release

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

* [Comma-separated Values - Wikipedia](https://en.wikipedia.org/wiki/Comma-separated_values)
* [SQLite](https://sqlite.org/index.html)
* [sqlite-utils](https://sqlite-utils.datasette.io/)
