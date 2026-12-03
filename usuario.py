class Usuario:

    def __init__(self, correo: str, contrasenia: str ):
        self.__correo= correo 
        self.__contrasenia = contrasenia 


    @property 
    def  correo (self) ->str:
        return self.__correo

    @property
    def contrasenia(self) -> str:
        return self.__contrasenia

    def  __str__(self) -> str:
        return f"Usuario: {self.__correo}"
    