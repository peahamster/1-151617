import csv
with open('moscow.csv', encoding='utf-8') as file:
    for row in csv.reader(file): 