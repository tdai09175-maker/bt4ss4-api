from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

students=[
    {

  "full_name": "Nguyen Van A",

  "email": "vana@gmail.com",

  "age": 20,

  "course": "python",

  "phone": "0987654321"

}
]

class Student(BaseModel):
    full_name:str
    email:str
    age:int
    course:str
    phone:str

@app.post('/student')
def add_student(student:Student):
    data=[]
    if student.full_name=='':
        return{
            'message':'Không được để trống tên'
        }
    if len(student.full_name) < 3:
        return{
            'message':'Không được ít hơn 3 kí tự'
        }
    
    if student.email=='' or '@' not in student.email:
        return{
            'message':'Hãy nhập đúng định dạng'
        }
    
    for i in range(0,len(students)):
        if students[i]['email']==student.email:
            return{
                'message':'Email đã bị trùng'
            }
        
    students.append(student.model_dump())
    
    return{
        'message':'Thêm thành công',
        'data':students
    }