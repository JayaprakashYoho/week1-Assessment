import csv

#
class InvalidSalaryError(Exception):
    def __init__(self, salary):
        super().__init__(f"invalid salary: {salary}")
        self.salary = salary

#*args **kwars
def bonus(salary,rate=0.1,*extras,**options):
    result = salary*rate+ sum(extras)
    if"cap" in options:
        result = min(result,options["cap"])
    return result

#employee
class Employee:
    def __init__(self,name,salary):
        if salary < 0:
            raise InvalidSalaryError(salary)
        self.name = name
        self.salary = salary

    def annual_salary(self):
        return self.salary *12
    def get_details(self):
         return f"{self.name} earns {self.salary} per month"   

class Manager(Employee):
    def __init__(self,name,salary,team_size):
        super().__init__(name,salary)
        self.team_size = team_size

    def get_details(self):
        return f"{super().get_details()} and manages {self.team_size} people"
     
with open("employees.csv", newline="")as f:
    rows = list(csv.DictReader(f))
    for r in rows:
        r["salary"] = int(r["salary"])

#above 50000
above_50k = [r["name"] for r in rows if r["salary"]> 50000]
print("Above 50000:",above_50k)

#map lambda
raised = list(map(lambda r:{**r,"salary": r["salary"] * 1.1}, rows))

#
chennai = list(filter(lambda r: r["city"].strip() == "Chennai", raised))
print("Chennai:", [r["name"] for r in chennai])

#for loop
processed =[]
for r in rows:
    if["salary"]==0:

        continue
    processed.append(r["name"])
    if r["salary"] > 85000:
        break
try:
    Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Transaction finished")            

