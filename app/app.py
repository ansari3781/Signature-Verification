from fastapi import FastAPI, HTTPException,File, UploadFile,Request
from app.signature import match
import os
import tempfile
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

templates = Jinja2Templates(directory="./app/template")


app = FastAPI()

@app.get("/",response_class=HTMLResponse)
async def read_root(request:Request):
    return templates.TemplateResponse("index.html",context={"request": request})

@app.post("/uploadfile/",response_class=HTMLResponse)
async def create_upload_file(request:Request,sign1: UploadFile = File(...),sign2: UploadFile = File(...),):
    with tempfile.NamedTemporaryFile(delete=False) as temp1, tempfile.NamedTemporaryFile(delete=False) as temp2:
        temp1.write(await sign1.read())
        temp1.seek(0)
        temp2.write(await sign2.read())
        temp2.seek(0)
        res = await match(temp1.name, temp2.name)
    os.unlink(temp1.name)
    os.unlink(temp2.name)
   
    return templates.TemplateResponse("upload.html",context={"similarity":res,"sign1":sign1.filename,"sign2":sign2.filename,"request": request})
    