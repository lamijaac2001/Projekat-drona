import multiprocessing
import time
import random
import matplotlib.pyplot as plt


# 1. PROCES: Fizika simulatora (PX4 SITL)
def fizika_drona(podaci, log):
    for _ in range(5):
        start = time.time()
        visina = 10.0 + random.uniform(-0.1, 0.1)
        podaci['visina'] = visina
        print(f"[PROCES 1 - FIZIKA]: Racuna se fizika... Trenutna visina: {visina:.2f}m")
        time.sleep(0.8)
        end = time.time()
        log.append(('Fizika', start, end))


# 2. PROCES: Kontrolna logika (Autopilot)
def kontrola_autopilota(podaci, log):
    for _ in range(5):
        start = time.time()
        v = podaci.get('visina', 10.0)
        print(f"[PROCES 2 - AUTOPILOT]: Cita se visina {v:.2f}m i salju komande.")
        time.sleep(1.0)
        end = time.time()
        log.append(('Autopilot', start, end))


# 3. PROCES: AI Nadzor
def ai_nadzor(podaci, log):
    for _ in range(5):
        start = time.time()
        print("[PROCES 3 - AI]: Analizira se stabilnost sistema...")
        time.sleep(1.2)
        end = time.time()
        log.append(('AI Nadzor', start, end))


def nacrtaj_grafikon(log_lista):
    plt.figure(figsize=(10, 6))
    boje = {'Fizika': 'teal', 'Autopilot': 'orange', 'AI Nadzor': 'red'}
    os_y = {'Fizika': 3, 'Autopilot': 2, 'AI Nadzor': 1}

    pocetno_vrijeme = min([unf[1] for unf in log_lista])

    for naziv, start, end in log_lista:
        trajanje = end - start
        relativni_start = start - pocetno_vrijeme
        plt.barh(os_y[naziv], trajanje, left=relativni_start, color=boje[naziv], edgecolor='black')

    plt.yticks([3, 2, 1], ['Proces 1: Fizika', 'Proces 2: Autopilot', 'Proces 3: AI Nadzor'])
    plt.xlabel('Vrijeme (sekunde)')
    plt.title('Gantogram paralelnog izvrsavanja procesa (Teorija 07/08)')
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    print("=" * 60)
    print(">>> Paralelna simulacija sa grafikonom <<<")
    print("=" * 60)

    with multiprocessing.Manager() as manager:
        zajednicki_podaci = manager.dict()
        zajednicki_podaci['visina'] = 10.0
        log_vremena = manager.list()

        p1 = multiprocessing.Process(target=fizika_drona, args=(zajednicki_podaci, log_vremena))
        p2 = multiprocessing.Process(target=kontrola_autopilota, args=(zajednicki_podaci, log_vremena))
        p3 = multiprocessing.Process(target=ai_nadzor, args=(zajednicki_podaci, log_vremena))

        p1.start()
        p2.start()
        p3.start()

        p1.join()
        p2.join()
        p3.join()

        print("=" * 60)
        print(">>> Generisanje grafikona... <<<")
        print("=" * 60)

        nacrtaj_grafikon(list(log_vremena))
