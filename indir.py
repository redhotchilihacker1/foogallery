import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, EmailStr

app = FastAPI()
KLASOR = '/srv/dosyalar'


@app.get('/indir')
def indir(ad: str):
    yol = os.path.join(KLASOR, ad)
    if '..' in ad or not os.path.realpath(yol).startswith(KLASOR):
        raise HTTPException(400)
    return FileResponse(yol)


class Kayit(BaseModel):
    ad: str
