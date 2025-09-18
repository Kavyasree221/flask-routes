from flask import Flask, jsonify,request

app = Flask(__name__)

students =[
    {"id":1,"name":"Alice","age":20},
    {"id":2,"name":"Tom","age":15},
    {"id":3,"name":"Joe","age":19}
]

@app.route("/")
def home():
     return "welcome to the student api!"

@app.route("/students",methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students",methods=["post"])
def add_students():
    new_students ={
        "id":len (students)+1,
        "name":request.json.get("name"),
        "age":request.json.get("age") 
    }
    students.append(*new_student)
    return jsonify(new_student),201

@app.route("/students",methods=["PUT"])
def update_students(id):
    student = new((s for s in students if s["id"] ==id),None)
    if student is None:
        return jsonify({"erroe":"student not found"}),404
    data = request.json
    if "name" not in data or "age" not in data:
       return jsonify({"error":"PUT requires both 'name' and 'age'"})

    #replace only with new values
    student["name"] = data["name"]
    student["age"] = data["age"]
    return jsonify(student),200

@app.route("/students/<int:id>", methods=["DELeTE"])
def delete_student(id):
    global students
    students =[s for s in students if s["id"]!=id]
    return jsonify({"mesage":"students deleted"}),200

@app.route("/students/<int:id>", methods=["PATCH"])
def patch_students(id):
    global students
    student =((s for s in students if s["id"]==id),None)
    if not student:
        return jsonify({"error" :"student not found"}),404
        students.update(request.json)
        return jsonify(student),201



    if __name__ =="__main__":
        app.run(debug=true,port=5000)
   
    


