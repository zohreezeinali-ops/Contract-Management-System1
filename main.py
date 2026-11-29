import sqlite3
from datetime import datetime,date
connection=sqlite3.connect("contracts.db")
cursor =connection.cursor()
cursor.execute("PRAGMA table_info(contracts)")
print(cursor.fetchall())
cursor.execute("""create  table if not exists contracts  (id integer primary key autoincrement,title text not null,contractor text not null,amount real not null,end_date text not null)""")
connection.commit()


def add_contracts():
    title=input("Enter title: ")
    contractor=input("Enter contractor: ")

    print(contractor)
    amount=input("Enter amount: ")
    end_date=input("Enter end date: ")


    cursor.execute("""insert into contracts(title,contractor,amount,end_date) values (?,?,?,?)""",(title,contractor,amount,end_date))

    connection.commit()
    print("contract saved successfully.")


##namayeshe #etelaat
def show_contracts():
    cursor.execute("select * from contracts")
    contracts=cursor.fetchall()
    if contracts:
        print(f"{'id':<8}{'title':<20}{'contractor':<20}{'amount':<20}{'end_date':<20}")
        print("-"*80)
        for  contract in contracts:

            print(f"{contract[0]:<8}{contract[1]:<20}{contract[2]:<20}{contract[3]:<20}{contract[4]:<20}")


    else:
        print("contract not found.")

#check_date
def check_contract_alerts():
    connection=sqlite3.connect("contracts.db")
    cursor =connection.cursor()
    cursor.execute("select id,title,end_date from  contracts")
    contracts=cursor.fetchall()
    print(contracts)
    today=date.today()
    for contract in contracts:
        contract_id=contract[0]
        title=contract[1]
        end_date=contract[2]
        print("end date:",repr(contract[2]))
        print("title:",contract[1])
        print("date:",repr(contract[2]))
        end_date=datetime.strptime(contract[2],'%Y-%m-%d').date()
        remaining_days=(end_date - today).days
        if 0 <= remaining_days <= 7 :
            print(f"!!!!!!warning!!!!!:contract with id '{contract_id}'and title'{title}' with end_date'{end_date}'ends in {remaining_days} days.")



#search
def search_contracts():
    name=input("Enter contractor name: ")
    cursor.execute("select * from contracts where contractor=?",(name,))

    results=cursor.fetchall()

    for contract in results:
        print(contract)

#delete
def delete_contracts():
    del_title=input("Enter contract title to delete: ")
    cursor.execute("delete from contracts where  title = ? ",(del_title,))
    connection.commit()
    if cursor.rowcount >0:
        print("contract deleted successfully.")
    else:
        print("contract not found.")

#edit
def edit_contracts():
    title =input("Enter contract title to edit: ")
    contract_id=input("Enter id: ")
    print(" 1. edit title")
    print(" 2. edit contractor")
    print(" 3. edit contract amount")
    print(" 4. edit contract end_date")


    choice = input("Enter choice a field: ").strip()
    if choice == "1":
        new_value=input("Enter new contract title: ")
        cursor.execute(" update contracts set  title=? where id=?", (new_value,contract_id ))

    elif choice == "2":
        new_value=input("Enter new contract contractor: ")
        cursor.execute(" update contracts set contractor=?  where id=?",(new_value,contract_id))
    elif choice == "3":
        new_value=input("Enter new contract amount: ")
        cursor.execute(" update contracts set amount=?  where id=? ", (new_value, contract_id))
    elif choice == "4":
        new_value=input("Enter new contract end_date: ")
        cursor.execute(" update contracts set end_date=? where id=? ",(new_value,contract_id))
    else:
        print("invalid choice")



    if cursor.rowcount >0:
        connection.commit()
        print("contract updated successfully.")
    else:
        print("contract not found.")





while True:
    print("\n contract management system")
    print("1. add contract")
    print("2. show contracts")
    print("3. search contracts")
    print("4. edit contract")
    print("5. delete contract")
    print("6. exit")


    choice=int(input("Enter choice: ").strip())
    print("you choise: ",repr(choice))
    check_contract_alerts()
    if choice == 1:
        add_contracts()
    elif choice == 2:
        show_contracts()
    elif choice == 3:
        search_contracts()
    elif choice == 4:
        edit_contracts()
    elif choice == 5:
        delete_contracts()
    elif choice == 6:
        print(" goodbye ")
        break
    else:
        print("invalid choice")




