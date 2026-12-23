import random
import time
import matplotlib.pyplot as plt


def simuliraj_let_za_grafik():
    napon = 12.6
    procenat = 100.0
    napon_historija = []
    print(">>> Pokrece se simulacija leta za graficki prikaz...")

    for i in range(1, 31):  # 30 sekundi leta
        sum_senzora = random.uniform(-0.05, 0.05)
        potrosnja = random.uniform(1.2, 3.0)

        procenat -= potrosnja
        trenutni_napon = napon - (100 - procenat) * 0.02 + sum_senzora
        napon_historija.append(trenutni_napon)

        if i % 5 == 0:
            print(f"Vrijeme: {i}s | Napon: {trenutni_napon:.2f}V | Baterija: {max(0, procenat):.1f}%")
        time.sleep(0.05)

    return napon_historija


if __name__ == "__main__":
    podaci = simuliraj_let_za_grafik()

    plt.figure(figsize=(10, 5))
    plt.plot(podaci, label='Napon baterije (V)', color='red', linewidth=2)
    plt.axhline(y=11.1, color='blue', linestyle='--', label='Kriticni prag (11.1V)')
    plt.title('Model energetske potrosnje drona (Simulacija praznjenja)')
    plt.xlabel('Vrijeme (s)')
    plt.ylabel('Napon (V)')
    plt.legend()
    plt.grid(True, linestyle=':', alpha=0.7)

    print("\nGrafikon je generisan. Zatvorite prozor grafikona da zavrsite.")
    plt.show()
