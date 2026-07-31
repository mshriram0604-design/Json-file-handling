import json
with open("employees_large_sample.json","r") as file:
    data= json.load(file)
    employees = data["employees"]
    leaddict=[]
    maindict=[]
    for emp in employees:
        position = emp["position"]
        if emp["position"] == 'Lead' and emp["isActive"] == True:
            leaddict.append(emp)
            emp["skills"].append('Python')
            emp["address"] = f"{emp['address']['street']}, {emp['address']['city']}, {emp['address']['state']}, {emp['address']['zipCode']}"
            emp["email"]= f"{emp['firstName'].lower()}.{emp['lastName'].lower()}@company.com"
    for emp1 in employees:
        if emp1["position"] == "Senior":
            emp1["skills"].append("Angular")
            emp1["address"] = f"{emp1['address']['street']}, {emp1['address']['city']}, {emp1['address']['state']}, {emp1['address']['zipCode']}"
            emp1["email"]= f"{emp1['firstName'].lower()}.{emp1['lastName'].lower()}@company.com"
            maindict.append(emp1)
        elif emp1["position"] == "Junior":
            emp1["skills"].append("AWS")
            emp1["address"] = f"{emp1['address']['street']}, {emp1['address']['city']}, {emp1['address']['state']}, {emp1['address']['zipCode']}"
            emp1["email"]= f"{emp1['firstName'].lower()}.{emp1['lastName'].lower()}@company.com"
            maindict.append(emp1)
with open("Lead.json","w") as file:
    json.dump(leaddict,file,indent=4)
with open("Main.json","w") as file:
    json.dump(maindict,file,indent=4)
print("Completed!!!")
        
             