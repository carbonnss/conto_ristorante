from operator import itemgetter

def leggi_ordine(nome_file):
    infile = open(nome_file, "r", encoding="utf-8")
    lines = infile.readlines()

    lista_ordini = []
    for line in lines:
        line = line.rstrip()
        campo = line.split(',')

        ordini = {'id': campo[0],
                  'quantity': campo[1]}
        lista_ordini.append(ordini)

    infile.close()
    return lista_ordini


def leggi_menu(nome_file):
    infile = open(nome_file, "r", encoding="utf-8")
    lines = infile.readlines()

    lista_prodotti = []
    for line in lines:
        line = line.rstrip()
        campo = line.split(',')

        prodotti = {'id': campo[0],
                    'descrizione': campo[1],
                    'costo': float(campo[2]),
                    'IVA': int(campo[3])}
        lista_prodotti.append(prodotti)

    infile.close()
    return lista_prodotti

def ricevuta(l_ordini, l_prodotti):
    print("\nRICEVUTA\n")
    lista_ricevute = []
    prezzi = []
    iva_totale = []
    for ordine in l_ordini:
        for prodotto in l_prodotti:
            if ordine['id'] == prodotto['id']:
                ricevuta = {'quantità': ordine['quantity'],
                            'nome': prodotto['descrizione'],
                            'prezzo': float(prodotto['costo']) * int(ordine['quantity']),
                            'iva': float(prodotto['IVA']),
                            'IVA_EURO': (float(prodotto['costo']) * int(ordine['quantity']) * float(prodotto['IVA'])) / 100}

                lista_ricevute.append(ricevuta)
                prezzi.append(ricevuta['prezzo'])
                iva_totale.append(ricevuta['IVA_EURO'])


    tabella = sorted(lista_ricevute, key=itemgetter('iva'), reverse=False)
    #tabella = sorted(lista_ricevute, key=lambda x: (x['iva'], -x['prezzo']))


    for i in tabella:
        print(f"{i['quantità']} {i['nome']:21} {i['prezzo']:21.2f}£ IVA {i['iva']:.2f}%")

    print()


    print(f" Totale:{sum(prezzi):.2f}£\n di qui IVA: {sum(iva_totale):.2f}£")


def main():

    nome_file_ordine = input("inserire nome file: ")
    # nome_file_ordine = "ordine.txt"
    try:
        lista_ordini = leggi_ordine(nome_file_ordine)
    except FileNotFoundError:
        print("ERRORE (file non trovato)")
        nome_file_ordine = input("nome del file: ")
        lista_ordini = leggi_ordine(nome_file_ordine)

    lista_prodotti = leggi_menu("menu.txt")

    ricevuta(lista_ordini, lista_prodotti)





main()
