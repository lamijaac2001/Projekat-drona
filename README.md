# Rojevi autonomnih dronova – Simulacije i verifikacija

Projekat: **Projektovanje i verifikacija asinhronog kontrolnog podsistema sa AI nadzorom za rojeve autonomnih letjelica**  
Univerzitet u Zenici, Politehnički fakultet – Softversko inženjerstvo  
Mentor: doc. dr. Mujo Hodžić  

## Sadržaj repozitorija

- `main.py` – Verifikacija Edge AI zahtjeva (Python okruženje i inicijalizacija YOLOv8 modela).
- `baterija_simulacija.py` – Simulacija pražnjenja baterije sa kritičnim pragom od 11.1 V.
- `sum_filter_simulacija.py` – Simulacija senzorskog šuma i digitalnog niskopropusnog filtera (`alpha = 0.15`).
- `monte_carlo_ai.py` – Monte Carlo analiza pouzdanosti AI intervencije (1000 iteracija).
- `paralelna_simulacija.py` – Paralelno izvršavanje procesa (Fizika, Autopilot, AI Nadzor) uz `multiprocessing` i gantogram.
- `tinkercad/tinkercad_ai_failsafe.ino` – Arduino Uno kod za asinhronu validaciju (`millis()`) sa HC-SR04 senzorom i AI Failsafe alarmom.
- `requirements.txt` – Potrebne Python biblioteke.

## Instalacija i pokretanje

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Pokretanje pojedinačnih simulacija:

```bash
python3 main.py
python3 baterija_simulacija.py
python3 sum_filter_simulacija.py
python3 monte_carlo_ai.py
python3 paralelna_simulacija.py
```

## PX4 SITL + Gazebo Harmonic (WSL2 / Ubuntu)

```bash
make px4_sitl gz_x500 -j1
```

Komande u PX4 terminalu:

```bash
commander status
commander takeoff
commander land
```
