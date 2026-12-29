from calc1 import Calculator1

class MockRequest:
    def __inti__(self, body: Dict) -> None:
        self.json = body
        
def test_calculate():
    mock_request = MockRequest(body = {number})
    
    
    calculator = Calculator1()
    
    response = calculator_1.calculate(mock_request)
    print()
    print(response)