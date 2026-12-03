import os
from dotenv import load_dotenv
load_dotenv()
import requests
import pytest_check as pyck

api_key = os.getenv("API_KEY")
url = "https://reqres.in/api/users/2"
header = {
    "x-api-key": api_key
}

def test_obtener_usuario_2():
    response = requests.get(url,headers=header)
    
    codigo = response.status_code
    data = response.json()
    
    #1 Status Code
    assert codigo == 200
    
    #2 Headers
    assert 'application/json' in response.headers['Content-Type']
    
    #3 Estructura
    assert isinstance(data,dict)#Que sea diccionario
    assert "data" in data
    assert isinstance(data["data"],dict)
    pyck.is_true({"id", "email", "first_name", "last_name"} <= data["data"].keys())
    
    #4Datos
    pyck.equal(data["data"]["id"],2) 
    pyck.equal(data["data"]["email"],"janet.weaver@reqres.in")  
    
    #5 Tiempo
    pyck.less(response.elapsed.total_seconds(),2) 
    
def test_crear_usuario():
    usuario = {
        "email":"maximoCosetti@gmail.com",
        "first_name":"Maximo",
        "last_name":"Cosetti",
        "job":"Actor"
    }
    
    response = requests.post(url,headers=header,json=usuario)
    data = response.json()
    
    assert response.status_code == 201
    assert 'application/json' in response.headers['Content-Type']
    assert isinstance(data,dict)#Que sea diccionario


    pyck.is_true({"id", "email", "first_name", "last_name","job"} <= data.keys())
    
    pyck.equal(data["email"], usuario["email"]) 
    pyck.equal(data["first_name"] , usuario["first_name"]) 
    pyck.equal(data["last_name"],usuario["last_name"]) 
    pyck.equal(data["job"] ,usuario["job"]) 
    
    
    


