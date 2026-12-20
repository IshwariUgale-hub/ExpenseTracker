expense = []
def ADD_Expense():

    name = input("Enter Expense Name: ")
    category = input("Enter Expense Category: ")
    Amount=float(input("enter Expense Amount:"))

    dic={"Name":name ,"Category":category,"Amount":Amount}
    expense.append(dic)

    print("Expense Added Successfully!")

def VIEW_Expense():    
 
    for i,item in enumerate(expense):
        print(f"{i+1}.  Name: {item['Name']}  Category: {item['Category']}  Amount: {item['Amount']}")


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
    


print("WELOCME TO  EXPENSE TRACKER!") 

while True:
    print("\n1. Add Expense\n2. View Expenses\n3. Calculate Total Exense\n4. Search Category\n5. Highest Expense\n6. Exit\n")
    print("--------------------------------------------------------------------")
    choice =int(input("\nEnter Your Choice: "))
    match choice:
        case 1: ADD_Expense()
        case 2: VIEW_Expense()
        case 3: Calucate_total_Expense()
        case 4: Search_Category()
        case 5: Highest_Expense()
        case 6: exit()
        case _: print("Invalid Choice! Please Try Again.")