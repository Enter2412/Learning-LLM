from pydantic import BaseModel ,ConfigDict

class ModelResponse(BaseModel):
    provider:str
    model:str
    content:str
    input_token:str
    output_token:str