import json 
from datetime import datetime
with open("Jsonproblems/sales_data_sample.json","r") as file:
    data = json.load(file)
    sales = data["transactions"]
    regiondict ={}
    for data in sales:
        region = data["region"]
        if region not in regiondict:
            regiondict[region]=[]
        regiondict[region].append(data)
    for region, records in regiondict.items():
        statusdict={}
        for i,record in enumerate(records,start=1):
            record["id"] = i
            record["total"] = "5000"
            status = record["status"]
            record["modified_date"] = datetime.now().strftime("%d/%m/%y")
            record["customerId"] = f"CUST{i:04d}"
            if status not in statusdict:
                statusdict[status] = []
            statusdict[status].append(record)
        for status, records in statusdict.items():
                            with open(f"{region}{status}.json","w") as file:
                                json.dump({"transaction":records},file,indent=4)
print("completed!!")