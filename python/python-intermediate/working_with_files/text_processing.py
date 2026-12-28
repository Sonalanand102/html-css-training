with open("employees.txt", "r", encoding="utf-8") as file:

    employee_from_engineering = []
    highest_salary = 0

    for line in file:

        line = line.strip()

        employee_data = line.split(",")

        # print("Employee Data:", employee_data)

        employee_id = employee_data[0]
        name = employee_data[1]
        department = employee_data[2]
        salary = int(employee_data[3])

        if salary > highest_salary:
            highest_salary = salary

        if department == "Engineering":
            employee_from_engineering.append(employee_data)


        print("Employee:", name)
        print("Department:", department)
        print("Salary:", salary)
        print("----------------")
    
    print("Employee ID:", employee_from_engineering)
    print("Highest Salary:", highest_salary)

    


# split(",") : Splits text using a comma delimiter