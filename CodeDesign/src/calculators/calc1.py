from flask import request
from typing import Dict
class Calculator1:
    def calculate(self, request) -> Dict:
        body = request.json
        input_data = self.__validate(body)
        
    def __validate(self, body:Dict) -> float:
        if "number" not in body:
            raise Exception("body error")
        
        input_data = body["number"]
        return input_data