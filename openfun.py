import csv
with open("D:/Saraswati/SQL queries/file handling/Students Performance.csv",newline=''):
    data = csv.reader(csvfile, delimiter='')
    for row in data:
        print(''.join(row))


import csv

file_path = "D:/Saraswati/SQL queries/file handling/Students Performance.csv"

with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
    data = csv.reader(csvfile, delimiter=",")
    for row in data:
        print(row)