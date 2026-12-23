// Definicija pinova
const int trigPin = 9;
const int echoPin = 8;
const int ledFizika = 10;
const int ledAutopilot = 11;
const int ledAI = 12;

// Timing za paralelizam
unsigned long prosloVrijemeFizika = 0;
unsigned long prosloVrijemeAutopilot = 0;

// FILTER (Robusnost)
float filtriranaVisina = 0;
float alpha = 0.2; // Koeficijent filtera

// Logicka varijabla koja sprecava neprekidno zatrpavanje monitora porukama
bool alarmAktivan = false;

void setup() {
  Serial.begin(9600);
  pinMode(trigPin, OUTPUT);
  pinMode(echoPin, INPUT);
  pinMode(ledFizika, OUTPUT);
  pinMode(ledAutopilot, OUTPUT);
  pinMode(ledAI, OUTPUT);
}

void loop() {
  unsigned long trenutno = millis();

  // PROCES 1: Simulacija fizike i senzora (Izvrsava se svakih 100 ms)
  if (trenutno - prosloVrijemeFizika >= 100) {
    digitalWrite(ledFizika, !digitalRead(ledFizika));

    // Ocitavanje senzora visine
    digitalWrite(trigPin, LOW); delayMicroseconds(2);
    digitalWrite(trigPin, HIGH); delayMicroseconds(10);
    digitalWrite(trigPin, LOW);
    float sirovo = pulseIn(echoPin, HIGH) * 0.034 / 2;

    // Digitalno filtriranje
    filtriranaVisina = (alpha * sirovo) + ((1 - alpha) * filtriranaVisina);

    // Ispis za Serial Plotter (Radi samo kada alarm nije aktivan)
    if (!alarmAktivan) {
      Serial.print("Sirovo_Visina:"); Serial.print(sirovo);
      Serial.print(",");
      Serial.print("Filtrirano_Visina:"); Serial.println(filtriranaVisina);
    }

    prosloVrijemeFizika = trenutno;
  }

  // PROCES 2: Autopilot i AI Nadzor (Izvrsava se svakih 500 ms)
  if (trenutno - prosloVrijemeAutopilot >= 500) {
    digitalWrite(ledAutopilot, !digitalRead(ledAutopilot));

    int stanjeBaterije = analogRead(A0); // Cita se potenciometar

    // AI LOGIKA ZA FAILSAFE (Aktivira se ako vrijednost padne ispod 400)
    if (stanjeBaterije < 400) {
      digitalWrite(ledAI, HIGH); // Pali se crveni alarm

      if (!alarmAktivan) {
        Serial.println(">>> AI ALARM: KRITICAN NAPON BATERIJE! <<<");
        alarmAktivan = true;
      }
    } else {
      digitalWrite(ledAI, LOW); // Gasi se crveni alarm
      alarmAktivan = false;
    }

    prosloVrijemeAutopilot = trenutno;
  }
}
