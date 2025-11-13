from operator import itemgetter


def leggi_menu(nome_file):
    lista_menu = []
    with open(nome_file, 'r', encoding='utf-8') as f:
        for line in f:
            campi = line.rstrip().split(',')
            lista_menu.append({'id': campi[0],
                               'prodotto': campi[1],
                               'prezzo': float(campi[2]),
                               'iva': int(campi[3])})

    return lista_menu


def leggi_ordine(nome_file):
    lista_ordini = []
    with open(nome_file, 'r', encoding='utf-8') as f:
        for line in f:
            campi = line.rstrip().split(',')
            lista_ordini.append({'id': campi[0],
                                 'qt': int(campi[1])})

    return lista_ordini


def ricevuta(l_menu, l_ordini):
    lista_ricevuta = []
    prezzo_tot = []
    iva_tot = []
    for ordini in l_ordini:
        for menu in l_menu:
            if ordini['id'] == menu['id']:
                ricevuta = {'prodotto': menu['prodotto'],
                            'qt': ordini['qt'],
                            'prezzo': ordini['qt'] * menu['prezzo'],
                            'iva': menu['iva']}

                prezzo_tot.append(ricevuta['prezzo'])
                iva_tot.append((ricevuta['prezzo'] * ricevuta['iva']) / 100)
                lista_ricevuta.append(ricevuta)


    return lista_ricevuta, prezzo_tot, iva_tot

def stampa(l_ricevuta, prezzo_tot, iva_tot):

    print("RICEVUTA\n")
    for prodotto in sorted(l_ricevuta, key=itemgetter('iva')):
        print(f"{prodotto['qt']}  {prodotto['prodotto']:<21} {prodotto['prezzo']:>12.2f} IVA {prodotto['iva']:>5.2f}%")

    print(f"\nTotale: {sum(prezzo_tot):.2f}€")
    print(f"Di cui IVA: {sum(iva_tot):.2f}€")
    print()
def main():
    lista_menu = leggi_menu('menu.txt')
    # print(lista_menu)
    lista_ordini = leggi_ordine('ordine.txt')
    # print(lista_ordini)

    lista_ricevuta, prezzo_tot, iva_tot = ricevuta(lista_menu, lista_ordini)
    stampa(lista_ricevuta, prezzo_tot, iva_tot)

main()



