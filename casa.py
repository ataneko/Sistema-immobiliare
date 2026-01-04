import persona

class Casa:
    def __init__(self,codice,prezzo,n_vani,mq,ascensore,\
                 condominio,garage,indir,cap,comune,pv,propr):
            self.__codice=codice
            self.__prezzo=prezzo
            self.__n_vani=n_vani
            self.__mq=mq
            self.__ascensore=ascensore
            self.__condominio=condominio
            self.__garage=garage
            self.__indirizzo=indir
            self.__cap=cap
            self.__comune=comune
            self.__pv=pv
            self.__proprietario=propr
    
    def get_codice(self):
        return self.__codice
    def set_codice(self,codice):
        self.__codice=codice

    def get_prezzo(self):
        return self.__prezzo
    def set_prezzo(self,prezzo):
        self.__prezzo=prezzo

    def get_n_vani(self):
        return self.__n_vani
    def set_n_vani(self,n_vani):
        self.__n_vani=n_vani
    
    def get_mq(self):
        return self.__mq
    def set_mq(self,mq):
        self.__mq=mq

    def get_ascensore(self):
        return self.__ascensore
    def set_ascensore(self,ascensore):
        self.__ascensore=ascensore

    def get_condominio(self):
        return self.__condominio
    def set_condominio(self,condominio):
        self.__condominio=condominio
    
    def get_garage(self):
        return self.__garage
    def set_garage(self,garage):
        self.__garage=garage
    
    def get_indirizzo(self):
        return self.__indirizzo
    def set_indirizzo(self,indir):
        self.__indirizzo=indir

    def get_cap(self):
        return self.__cap
    def set_cap(self,cap):
        self.__cap=cap
    
    def get_comune(self):
        return self.__comune
    def set_comune(self,comune):
        self.__comune=comune

    def get_pv(self):
        return self.__pv
    def set_pv(self,pv):
        self.__pv=pv

    def get_proprietario(self):
        return self.__proprietario
    def set_proprietario(self,propr):
        self.__proprietario=propr

    def __str__(self):
        return (f"Codice: {self.__codice}, Prezzo: {self.__prezzo:.2f}, Numero Vani: {self.__n_vani}\n"
               f"Metri Quadri: {self.__mq}, Ascensore: {self.__ascensore}, Condominio: {self.__condominio}\n"
               f"Garage: {self.__garage}, Indirizzo: {self.__indirizzo}, CAP: {self.__cap}\n"
               f"Comune: {self.__comune}, Provincia: {self.__pv}\n"
               f"Proprietario - {self.__proprietario}")
    
    def get_all_info(self): #metodo che restituisce tutte le info in una stringa separata da virgole
        return str(self.__codice)+','+str((format(self.__prezzo),".2f"))+','+str(self.__n_vani)+','+\
               str(self.__mq)+','+str(self.__ascensore)+','+str(self.__condominio)+','+\
               str(self.__garage)+','+self.__indirizzo+','+str(self.__cap)+','+\
               self.__comune+','+self.__pv+','+self.__proprietario.get_all_info()
    
