import casa
import persona

#Nome del file in cui salvare le case
NOME_FILE = 'case.csv'

#Lista di tutte le province disponibili 
lista_pv=["AG", "AL", "AN", "AO", "AR", "AP", "AT", "AV", "BA", "BT",\
          "BL", "BN", "BG", "BI", "BO", "BZ", "BS", "BR", "CA", "CL",\
          "CB", "CE", "CT", "CZ", "CH", "CO", "CS", "CR", "KR", "CN",\
          "EN", "FM", "FE", "FI", "FG", "FC", "FR", "GE", "GO", "GR",\
          "IM", "IS", "AQ", "SP", "LT", "LE", "LC", "LI", "LO", "LU",\
          "MC", "MN", "MS", "MT", "ME", "MI", "MO", "MB", "NA", "NO",\
          "NU", "OR", "PD", "PA", "PR", "PV", "PG", "PU", "PE", "PC",\
          "PI", "PT", "PN", "PZ", "PO", "RG", "RA", "RC", "RE", "RI",\
          "RN", "RM", "RO", "SA", "SS", "SV", "SI", "SR", "SO", "SU",\
          "TA", "TE", "TR", "TO", "TP", "TN", "TV", "TS", "UD", "VA",\
          "VE", "VB", "VC", "VR", "VV", "VI", "VT"]

#funzione che salva il dizionario delle case in un file csv correttamente formattato usando il metodo get_all_info() della classe casa
def salva_casa(dizionario):
    print("=====================================")
    print("Inizializzazione salvataggio database")
    try:
        with open(NOME_FILE, 'w') as file:
            all_keys = dizionario.keys()
            for chiave in all_keys:
                line=dizionario[chiave].get_all_info()
                file.write(line + '\n')
            file.close()
            print("Database salvato con successo!")
            print("=====================================")
    except Exception as e:
        print("Errore durante il salvataggio:",e)

#questa funzione verrà chiamata almeno una volta ad inizializzazione programma 
def carica_case(dizionario):
    print("=====================================")
    print("Caricamento case...")
    try:
        csv_file = open(NOME_FILE, 'r')
        for riga in csv_file:
            line_info=riga.rstrip('\n').split(',')
            p=persona.Persona(line_info[11],line_info[12],line_info[13])  #gli index non sono arbitrari ma sono in ordine di scrittura nel file csv
                    
            c=casa.Casa(line_info[0],float(line_info[1]),int(line_info[2]),\
                        float(line_info[3]),line_info[4],line_info[5],\
                        line_info[6],line_info[7],line_info[8],\
                        line_info[9],line_info[10],p)

            dizionario[c.get_codice()]=c
        csv_file.close()
        print("Case caricate con successo!")
        print(">>> Case inserite:", len(dizionario),"<<<")
        print("=====================================")
    except FileNotFoundError:
        print("Nessun file di case trovato. Si prega di aggiungere una casa.")
    except Exception as e:
        print("Errore durante il caricamento delle case:", e)

def cerca_casa_in_range(min,max,case):
    print("=====================================")
    print("Ricerca case nel range specificato...")
    print()
    if len(case):
        for key in case:
            if case[key].get_prezzo() >=min or case[key].get_prezzo()<=max:
                print(case[key])
                print("=====================================")
        print("Ricerca completata.")
    else:
        print("Database vuoto, ricerca terminata.")

    print("=====================================")

def display_menu():
    print("===== Gestionale Case =====")
    print("1. Aggiungi Casa")
    print("2. Visualizza Case")
    print("3. Ricerca in range di prezzo")
    print("4. Salva Case su File")
    print("5. Carica Case da File")
    print("6. Elimina Casa")
    print("7. Esci")
    print("=========================")
    while True:
        try:
            selection = int(input("Seleziona un'opzione (1-6): "))
            if 1 <= selection <= 7:
                print()
                return selection
            else:
                print("Input non valido. Si prega di inserire un numero tra 1 e 6.")
        except ValueError:
            print("Input non valido. Si prega di inserire un numero")


AGGIUNGI=1
VISUALIZZA=2
RICERCA = 3
SALVA=4
CARICA=5
ELIMINA=6
ESCI=7

def chiedi_numero(prompt, tipo=float):
    valido = False
    while not valido:
        try:
            if tipo == int:
                valore = int(input(prompt))
            else:
                valore = float(input(prompt))
            valido = True
        except ValueError:
            print("Input non valido. Si prega di inserire un numero.")
    return valore

def chiedi_s_n(prompt):
    valido = False
    while not valido:
        valore = (input(prompt)).upper()
        if valore in ['S', 'N']:
            valido = True
        else:
            print("Input non valido. Si prega di inserire 'S' o 'N'.")
    return valore

def chiedi_cap():
    controllo_cap=0
    cap_valido="0123456789"
    while controllo_cap!=5:
        valore = input("Inserisci il CAP (5 cifre numeriche): ")

        if len(valore) == 5:
            for char in valore:
                if char in cap_valido:
                    controllo_cap+=1
        
        if controllo_cap!=5 or len(valore)!=5:
            print("Input non valido. Si prega di inserire un CAP di 5 cifre numeriche.")
            controllo_cap=0

    return valore

def chiedi_sigla_pv():
    valido = False
    while not valido:
        valore= (input("Inserisci la sigla della provincia: ")).upper()
        if valore in lista_pv:
            valido = True
        else:
            print("Input non valido. Si prega di inserire una sigla di provincia valida.")

    return valore

def chiedi_min_max():
    prezzo_min = chiedi_numero("Inserisci il prezzo minimo: ", float)
    prezzo_max = chiedi_numero("Inserisci il prezzo massimo: ", float)
    p_min =min(prezzo_min, prezzo_max)
    p_max =max(prezzo_min, prezzo_max)
    return p_min, p_max

def chiedi_info_casa(codice):
    try:
        prezzo = chiedi_numero("Inserisci il prezzo della casa: ", float)
        n_vani = chiedi_numero("Inserisci il numero di vani: ", int)
        mq = chiedi_numero("Inserisci i metri quadri: ", float)
        ascensore = chiedi_s_n("La casa ha l'ascensore? (S/N): ")
        condominio = chiedi_s_n("La casa è un condominio? (S/N): ")
        garage = chiedi_s_n("La casa ha il garage? (S/N): ")
        indirizzo = input("Inserisci l'indirizzo della casa: ")
        cap = chiedi_cap()
        comune = input("Inserisci il comune della casa: ")
        pv = chiedi_sigla_pv()

        print("Inserisci le informazioni del proprietario:")
        nome = input("Nome: ")
        cognome = input("Cognome: ")
        telefono = str(input("Telefono: "))

        while len(telefono)!=10 :   # controllo se il numero di telefono è valido e poi proseguo
            telefono = input("Telefono(10 cifre): ")

        proprietario = persona.Persona(nome, cognome, telefono)

        nuova_casa = casa.Casa(codice, prezzo, n_vani, mq, ascensore,\
                            condominio, garage, indirizzo, cap, comune,\
                            pv, proprietario)
        return nuova_casa
    except Exception as e:
        print("Errore durante l'inserimento delle informazioni della casa:", e)
        return None

def main():
    print()
    print("==============================================")
    print(">>>Benvenuto nel sistema di gestione case!<<<")
    print("==============================================")

    case_dict=dict()
    carica_case(case_dict)
    modifiche= False

    while True:
        choice = display_menu()

        if choice == AGGIUNGI:
            codice= input("Inserisci il codice univoco della casa: ")
            if codice not in case_dict:
                nuova_casa = chiedi_info_casa(codice)
                if nuova_casa:
                    case_dict[codice] = nuova_casa
                    print("============================")
                    print("Casa aggiunta con successo!")
                    print("============================")
                    modifiche = True
                else:
                    print("Impossibile aggiungere la casa a causa di un errore.")
            else:
                print("Errore: Il codice della casa esiste già. Si prega di utilizzare un codice univoco.")

        elif choice == VISUALIZZA:
            if len(case_dict):
                for codici in case_dict:
                    print(case_dict[codici])
                    print("============================")
            else:
                print("Gestionale vuoto.")
        elif choice == RICERCA:
            min,max = chiedi_min_max()
            cerca_casa_in_range(min,max,case_dict)
        elif choice == SALVA:
            salva_casa(case_dict)
        elif choice == CARICA:
            carica_case(case_dict)
        elif choice == ELIMINA:
            codice_da_eliminare = input("Inserisci il codice della casa da eliminare: ")
            if codice_da_eliminare in case_dict:
                del case_dict[codice_da_eliminare]
                print("Casa eliminata con successo.")
                modifiche = True
            else:
                print("Errore: Codice della casa non trovato.")
            
        elif choice == ESCI:
            if len(case_dict)>0 and modifiche == True:
                print("Rilevate modifiche al sistema, salvataggio in corso...")
                salva_casa(case_dict)
            print("Uscita dal programma.")
            break

if __name__ == "__main__":
    main()