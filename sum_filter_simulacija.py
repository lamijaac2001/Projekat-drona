import random
import matplotlib.pyplot as plt


def simulacija_robusnosti_senzora():
    prava_visina = [15.0] * 100  # Dron treba odrzavati visinu od 15 metara
    ocitana_visina = []
    filtrirana_visina = []

    # ALGORITAM: Digitalni niskopropusni filter (Low-pass filter)
    alfa = 0.15
    prethodna_vrijednost = 15.0

    print(">>> POKRETANJE TESTA ROBUSNOSTI NA SENZORSKE SMETNJE <<<")

    for i in range(100):
        # Generisanje jakog stohastickog suma
        sum_smetnja = random.uniform(-2.5, 2.5)
        trenutno_ocitanje = prava_visina[i] + sum_smetnja
        ocitana_visina.append(trenutno_ocitanje)

        # Implementacija filtera
        filtrirano = alfa * trenutno_ocitanje + (1 - alfa) * prethodna_vrijednost
        filtrirana_visina.append(filtrirano)
        prethodna_vrijednost = filtrirano

    plt.figure(figsize=(12, 6))
    plt.plot(ocitana_visina, label='Sirovi podaci (Senzorski sum)', color='red', alpha=0.3, linestyle='--')
    plt.plot(filtrirana_visina, label='Filtrirani podaci (Robusni algoritam)', color='green', linewidth=2.5)
    plt.axhline(y=15, color='black', label='Ciljna visina (Set-point)', linewidth=1)
    plt.title('Simulacija robusnosti drona na senzorske smetnje')
    plt.xlabel('Vrijeme (ms)')
    plt.ylabel('Visina (m)')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.6)

    print("\n[ANALIZA]: Zelena linija pokazuje kako algoritam filtrira smetnje.")
    plt.show()


if __name__ == "__main__":
    simulacija_robusnosti_senzora()
