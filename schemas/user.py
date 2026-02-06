from pydantic import BaseModel


class LoginParams(BaseModel):
    username: str
    password:str



class RegisterParams(BaseModel):
    username:str
    password:str
    repassword:str