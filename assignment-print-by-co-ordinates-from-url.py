import requests
import pandas as pd
from bs4 import BeautifulSoup

#############
#variables
#############

url = "https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub"

#############
#functions
#############
def getdata(url):
    
    returnText = ""
    
    r = requests.get(url)
    
    if r.status_code == 200:
        print("success")
        returnText = r.text
    else:
        print(f'Failed to retrieve the webpage. Status code: {r.status_code}')
        
    return returnText

def findChar(i,j, list):
    char = ' '
    for row in list:
        if row[0] == i and row[1] == j:
            char = row[2]
            return char
    return char

###############
#Read the data and parse it
#Find the table data
###############
html_text = getdata(url)
    
soup = BeautifulSoup(html_text, 'html.parser')


table = soup.find('table')

rows = table.find_all('tr')

data = []
for row in rows:
    cols = row.find_all('td')
    cols = [ele.text.strip() for ele in cols]
    data.append([ele for ele in cols if ele]) 

###################################
#row 0 is header
#We need rows from 1 onward
#We also need x and y co-ordinates (0th and 2nd elements in each row) to be integers
###################################
header = data[0]
l1 = []
x_vals = []
y_vals = []

for row in data[1:]:
    new_col0 = int(row[0])
    new_col1 = int(row[2])
    l1.append([new_col0, new_col1, row[1]])

    x_vals.append(new_col0)
    x_vals.sort()
    y_vals.append(new_col1)
    y_vals.sort()

#
#when y value changes then we need to move to the next line
#but we need to finish the x values from min to max first
#x value indicates the horizontal line. So, lop through all x values for agiven y value and then go to the next y value
#
for i in range(y_vals[0], y_vals[-1]+1):
    for j in range(x_vals[0], x_vals[-1]+1):
        print(findChar(j,i,l1), end='')
    print('')


