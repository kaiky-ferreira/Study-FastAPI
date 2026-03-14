##Import FastAPI
#FastAPI is a Python class that provides all the funtionality of your API
from fastapi import FastAPI

##Create an FastAPI "instance"
#This will be the main point of interaction to create all your API
app = FastAPI()


##When building APIs, you normally use these specific HTTP methods to perform a specific action.
#Normally you use:

#POST: to create data.
#GET: to read data.
#PUT: to update data.
#DELETE: to delete data.


##The @app.get("/") tells FastAPI that the function right below is in charge of handling requests that go to:
#the path `/`
#using a `get` operation
@app.get("/")
async def root():
    return {"message:" "Hello World"}

##That @something syntax in Python is called a "decorator".
#You put it on top of a function. Like a pretty decorative hat (I guess that's where the term came from).
#A "decorator" takes the function below and does something with it.
#In our case, this decorator tells FastAPI that the function below corresponds to the path / with an operation get.
#It is the "path operation decorator".
