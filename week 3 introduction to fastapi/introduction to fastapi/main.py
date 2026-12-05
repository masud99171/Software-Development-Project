from fastapi import FastAPI


app = FastAPI()
@app.get("/")
def hello():
    return "hello world"



@app.get("/about")
def hello():
    return "hello from about"


@app.get("/kibe")
def hello():
    return "eta onek baje chilo ,,, ar eta amar valo lagche na "