from flask import request
from typing import Dict



class Calculator1:
    def calculate(self, request) -> Dict:
        body = request.json
        input_data = self.__validate(body)
        split_number = input_data/3
        
        first_result = self.__firs_process(split_number)
        
        
        
    def __validate(self, body:Dict) -> float:
        if "number" not in body:
            raise Exception("body error")
        
        input_data = body["number"]
        return input_data
    
    
    def __firs_process(self, first_number:float)-> float:
        first_part = (first_number/4) + 7        
        second_part = (first_part**2)*0.257
        
        return second_part
    