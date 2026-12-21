import json
import os


print("Current directory:", os.getcwd())
print("JSON file location:", os.path.abspath("expense.json"))

def loadExpense():
    try:
        with open("expense.json","r",encoding="utf-8")as readFile:
            return json.load(readFile)
        
    except FileNotFoundError:
        return []

           

expense = loadExpense()
print("Loaded Expenses:", expense)

def saveExpense():
        with open("expense.json","w",encoding="utf-8") as writeFile:
            json.dump(expense,writeFile)
    


def ADD_Expense():

    name = input("Enter Expense Name: ")
    category = input("Enter Expense Category: ")
    Amount=float(input("enter Expense Amount:"))

    dic={"Name":name ,"Category":category,"Amount":Amount}
    expense.append(dic)

    saveExpense()

    print("Expense Added Successfully!")

def VIEW_Expense():    
    title="Expense Tracker System"
    print("\n"+ "="*80)
    print(f"{title:^80}")
    print( "="*80)
    print(f"{'N0':<8} {"Name":<20} {"Category":<20} {"Amount":>15}")
    print("-"*80)

    
    for i,item in enumerate(expense):
        print(f"{i+1:<8} {item['Name']:<20} {item['Category']:<20} {item['Amount']:>14.2f}")

    print("-"*80)


def Calucate_total_Expense():
    total=0
    for items in expense:
        total += items['Amount']
    print(f"Total Expenses: {total}")    


def Search_Category():
    c = input("Enter Category to search: ")
    found =False
    for i,items in enumerate(expense):
        if items['Category']==c:
          print(f" {i+1}. Name: {items['Name']}  Amount: {items['Amount']}")
          found =True
    if not found:
        print("No Expense Found in this Category!")

    ch=input("Did you want to total expense in this category (Y/N): ")     
    if ch.upper()=='Y':
        total =0
        for items in expense:
            if items['Category']==c:
                total += items['Amount']
        print(f"Total Expense in {c} Category: {total}")     
    else:
        print("Thank You!")    
           

def Highest_Expense():
    if not expense:
        print("No Expense Added yet!")
        return 

    max= expense[0]
    for items in expense:
        if items['Amount']>max['Amount']:
            max=items
    print(f"Highest Expense Amount: {max['Amount']} :\nName: {max['Name']} Category:{max['Category']}")


def DELETE_Expense():

    if not expense:
        print("Expense is empty")
        return

    VIEW_Expense()  

    index  =int(input("Enter Expense number to delete:"))
    if 1<=index<=len(expense):
        deleted=expense.pop(index-1)
        saveExpense()
        print(f"{deleted['Name']} deleted successfully!")
    else:
        print("Invalid Expense Number!")    

def UPDATE_Expense():
    VIEW_Expense()
    index =int(input("Enter Expense Number to Update:"))
    if 1<=index<=len(expense):
      item= expense[index-1]
      name=input("Enter Expense name: ")
      cat=input("Enter Category of expense: ")
      amt=float(input("Enter Expense Amount: "))

      item["Name"]=name
      item["Category"]=cat
      item["Amount"]=amt
      saveExpense()

      print("Expense Updated Successfully")  
      VIEW_Expense()             

    else:
       print("Invalid Expense Number!")

print("WELOCME TO  EXPENSE TRACKER!") 

while True:
    print("\n1. Add Expense\n2. View Expenses\n3. Calculate Total Exense\n4. Search Category\n5. Highest Expense\n6. Delete Expense\n7. Update Expense\n8. Exit\n")
    print("-"*80)
    choice =int(input("\nEnter Your Choice: "))
    match choice:
        case 1: ADD_Expense()
        case 2: VIEW_Expense()
        case 3: Calucate_total_Expense()
        case 4: Search_Category()
        case 5: Highest_Expense()
        case 6: DELETE_Expense()
        case 7: UPDATE_Expense()
        case 8: exit()
        case _: print("Invalid Choice! Please Try Again.")