import json
import os
import pytest
import csv

from openpyxl import load_workbook, workbook
from dotenv import load_dotenv


def test_json():
    with open("data\\creds.json") as data:
        finalOutput = json.load(data)        
    print(finalOutput["negativeCreds"]["username"])

from csv import DictReader

def test_csvHandling():
     with open("data\\credentials.csv") as data:
          finalOutput=csv.DictReader(data)
          print(finalOutput)
          l1 = []
          for i in finalOutput:
            l1.append(i)           
           
          print(l1)
          print(l1[2]['username'])     

          

def test_excel():
        workbook = load_workbook("data\\sample_creds.xlsx") 
        sheetData = workbook["Sheet2"]   
        l1 = []
        for row in sheetData.iter_rows(min_row=2, values_only=True):
            l1.append(row)

        print(l1)



def test_excel_write():
        workbook = load_workbook("data\\sample_creds.xlsx") 
        sheetData = workbook["Sheet2"]
        #sheetData.delete_rows(5, sheetData.max_row)
        #sheetData.append(["test1","value12"])

        l1 = [["test2","Pass2"],["test3","Pass3"],["test4","Pass4"]]

        for i in l1:
             sheetData.append(i)
        workbook.save("data\\sample_creds.xlsx") 


def test_excel_write():
        workbook = load_workbook("data\\sample_creds.xlsx") 
        sheetData = workbook["Sheet2"]
        #sheetData["B5"]="Pass1"
        sheetData["A13"]="=SUM(A9:A12)"
        workbook.save("data\\sample_creds.xlsx")

#CLI -set nov3Username=testing123
#powershell- $env:nov3Username=testing123


def test_CLI():
     username = os.getenv("nov3Username")  
     password = os.getenv("nov3Password")
     print(username)
     print(password) 


#env
@pytest.mark.dh
def test_env():
     load_dotenv(".env.dev")
     print(os.getenv("nov3Username_env")) 
     print(os.getenv("nov3Password_env"))
     print(os.getenv("nov3url_env")) 
     # print(username)       
     # print(password)                               