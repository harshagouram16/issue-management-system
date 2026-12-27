import threading

workers={
    1: {"name": "Ravi", "skill": "Electrician", "hours": 0, "busy": False},
    2: {"name": "Kiran", "skill": "Electrician", "hours": 0, "busy": False},
    3: {"name": "Arun", "skill": "Plumber", "hours": 0, "busy": False},
    4: {"name": "Ramesh", "skill": "Plumber", "hours": 0, "busy": False},
    5: {"name": "Suresh", "skill": "Carpenter", "hours": 0, "busy": False}}
issues=[]
waiting_queue=[]
worker_order=[1, 2, 3, 4, 5]
issue_id=1

def assign_issue(issue):
    available=[]
    for wid in worker_order:
        worker=workers[wid]
        if worker["skill"]==issue["category"] and not worker["busy"]:
            available.append(wid)
    if not available:
        issue["status"]="Waiting"
        waiting_queue.append(issue)
        print("All suitable workers are busy.")
        print("Your issue has been added to the waiting queue.")
        return
    
    selected = min(available,key=lambda wid: workers[wid]["hours"])
    
    workers[selected]["busy"]=True
    issue["worker"]=selected
    issue["status"]="Assigned"
    
    worker_order.remove(selected)
    
    print("\nIssue assigned successfully!")
    print("Issue ID:", issue["id"])
    print("Assigned Worker:", workers[selected]["name"])
    
    timer=threading.Timer(
        issue["estimated_hours"]*3600,
        complete_work,
        args=(selected,issue["id"])
    )
    timer.daemon=True
    timer.start()

def complete_work(wid,iid):
    issue=next((i for i in issues if i["id"]==iid), None)

    if issue is None or issue["status"]!="Assigned":
        return
    
    workers[wid]["hours"]+=issue["estimated_hours"]
    
    workers[wid]["busy"]=False
    
    issue["status"]="Completed"
    
    worker_order.append(wid)
    
    print("\nIssue",iid,"has been completed.")
    print(workers[wid]["name"],"is now available.")
    process_waiting_queue()

def process_waiting_queue():
    for issue in waiting_queue[:]:
        available=[]

        for wid in worker_order:
            worker=workers[wid]
            if worker["skill"]==issue["category"] and not worker["busy"]:
                available.append(wid)
        if available:
            waiting_queue.remove(issue)
            assign_issue(issue)


def raise_issue():
    global issue_id
    customer=input("Enter customer name: ")
    description=input("Enter issue description: ")
    category=input(
        "Enter category (Electrician/Plumber/Carpenter): "
    ).title()

    if category not in ["Electrician","Plumber","Carpenter"]:
        print("Invalid category.")
        return
    try:
        estimated_hours=float(input("Enter estimated working hours: "))
    except ValueError:
        print("Enter valid working hours.")
        return

    if estimated_hours<=0:
        print("Working hours must be greater than zero.")
        return

    issue={
        "id":issue_id,
        "customer":customer,
        "description":description,
        "category":category,
        "estimated_hours":estimated_hours,
        "worker":None,
        "status":"Waiting"}
            
    issues.append(issue)
    issue_id+=1
    assign_issue(issue)


def view_status():
    print("\n========== WORKER STATUS ==========")
    for wid,worker in workers.items():
        status="Busy" if worker["busy"] else "Available"
        
        print(
            "ID:",wid,
            "| Name:",worker["name"],
            "| Skill:",worker["skill"],
            "| Completed Hours:",worker["hours"],
            "| Status:",status)

    print("\n========== YOUR ISSUE STATUS ==========")
    customer=input("Enter your customer name: ")
    found=False

    for issue in issues:
        if issue["customer"].lower()==customer.lower():
            found=True


             
            worker_name="Not Assigned"
            if issue["worker"] is not None:
                worker_name=workers[issue["worker"]]["name"]
            print("\nIssue ID:",issue["id"])
            print("Description:",issue["description"])
            print("Category:",issue["category"])
            print("Status:",issue["status"])
            print("Assigned Worker:",worker_name)



    if not found:
        print("No issues found for this customer.")

    print("\n========== WAITING QUEUE ==========")

    if not waiting_queue:
        print("No waiting issues.")
    else:
        for issue in waiting_queue:
            print(
                "Issue ID:",issue["id"],
                "| Category:",issue["category"])

while True:
    print("\n========== ISSUE MANAGEMENT ==========")
    print("1. Raise Issue")
    print("2. View Status")
    print("3. Exit")

    choice=input("Enter your choice: ")

    if choice=="1":
        raise_issue()

    elif choice=="2":
        view_status()

    elif choice=="3":
        print("Thank you!")
        break

    else:
        print("Invalid choice.")
