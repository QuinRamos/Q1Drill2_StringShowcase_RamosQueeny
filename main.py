from pyscript import document

def generate_message(event=None): 

 #values 
 name = document.getElementById("name").value 
 age = document.getElementById("age").value 
 school = document.getElementById("school").value 

 # multiline 
 message = f""" 
 🦋 Student Profile <br>
 ----------------------- <br> 
 Name : {name} <br> 
 Age : {age} <br> 
 School : {school} <br><br> 
 Notes: {name} is currently {age} years old and studies at {school}. """ 


 # display message 
 document.getElementById("result").innerHTML = message