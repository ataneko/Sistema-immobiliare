class Persona:
    def __init__(self, name, cognome, numero):
        self.__name = name
        self.__cognome = cognome
        self.__num = numero

    def get_name(self):
        return self.__name
    def set_name(self, name):
        self.__name = name
    
    def get_cognome(self):
        return self.__cognome
    def set_cognome(self, cognome):
        self.__cognome = cognome

    def get_numero(self):
        return self.__num
    def set_numero(self, numero):
        self.__num = numero

    def __str__(self):
        return f"Nome: {self.__name}, Cognome: {self.__cognome}, Numero: {self.__num}"

    def get_all_info(self): #metodo che restituisce tutte le info in una stringa separata da virgole
        return self.__name+','+self.__cognome+','+self.__num
