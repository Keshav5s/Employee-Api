from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel 
import uvicorn

app=FastAPI(title="Employee API")

#BaseModel
class Employee(BaseModel):
    name:str
    id:int
    salary:int
    
#SampleData
employees = [
     {"id":1,"name":"Rohan","salary":45000},
     {"id":2,"name":"Anil","salary":45000},
     {"id":3,"name":"Zubair","salary":45000}
]

#get-All Employees 
@app.get("/employees")
def get_employees():
    return employees 
    
#get-Employee by id
@app.get("/employees/{employee_id}")
def get_employee_id(employee_id:int):
    for employee in employees:
        if employee["id"]==employee_id:
            return employee
    raise HTTPException(status_code=404,detail="Employee Not Found")
    
#post
@app.post("/employees")
def create_employee(employee: Employee):
    new_employee={
     "id":max([s["id"] for s in employees], default=0) + 1,
     "name":employee.name,
     "salary":employee.salary
    }
    if new_employee not in employees:
        employees.append(new_employee)
        return{
         "message":"Employee Added",
         "employee": new_employee
        }
    else:
        return{
         "message":"Employee Already Exist",
         "employee": new_employee
        }
        
@app.put("/employees/{employee_id}")
def update_employee(employee:Employee,employee_id:int):
    for existing_employee in employees:
        if existing_employee["id"]==employee_id:
            existing_employee["name"]=employee.name
            existing_employee["salary"]=employee.salary
            
            return{
             "message":"Employee Updated Successfully",
             "employee": existing_employee
            }
    raise HTTPException(status_code=404, detail="Student not found")
    
#delete
@app.delete("/employees/{employee_id}")
def delete_employee(employee:Employee,employee_id:int):
    for employee in employees:         
         if employee["id"]== employee_id:
             employees.remove(employee)
             return{
              "message":"Employee Deleted Successfully"
             }
    raise HTTPException(status_code=404, detail="Employee not found")
    
if __name__=="__main__":
    uvicorn.run(app,host="0.0.0.0",port=8000)