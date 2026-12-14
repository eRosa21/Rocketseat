def decorador(func):
    def wrapper():
        print ("Antes de chamar")
        func()
        print("Depois de chamar")
    return wrapper

@decorador
def function():
    print("Função")

function()

class DecoradorClasse:
    def __init__(self, func):
        self.func = func

    def __call__(self, *args, **kwds):
        print ("Antes de chamar")
        self.func()
        print("Depois de chamar")
        pass

@DecoradorClasse
def segunda_funcao():
    print("Segunda Função chamada")

segunda_funcao()

