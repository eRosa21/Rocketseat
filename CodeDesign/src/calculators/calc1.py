from flask import request
from typing import Dict



class Calculator1:
    def calculate(self, request) -> Dict:
        body = request.json
        input_data = self.__validate(body)
        split_number = input_data/3
        
        first_result = self.__first_process(split_number)
        second_result = self.__second_process(split_number)
        
        final_part = first_result + second_result + split_number
        response = self.__format_response(final_part)
        
        return response
    
    def __validate(self, body:Dict) -> float:
        if "number" not in body:
            raise Exception("body error")
        
        input_data = body["number"]
        return input_data
    
    
    def __first_process(self, first_number:float)-> float:
        first_part = (first_number/4) + 7        
        second_part = (first_part**2)*0.257
        
        return second_part
    
    
    def __second_process(self, second_number:float)-> float:
        first_part = (second_number ** 2.121)
        second_part = (first_part/5 )+ 1
        
        return second_part
    
    def __format_response(self,final_part: float) -> Dict:
        return{
            "data":{
                "Calculator": 1,
                "result": round(final_part,2)
            }
        }