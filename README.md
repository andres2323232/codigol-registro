# Registro verificable de señales de fútbol

Este repositorio es un **registro público e inalterable** de las señales de un sistema de apuestas de fútbol
(Premier League, Bundesliga y Liga colombiana). El sistema en sí (modelo, datos, reglas) es privado; aquí solo
están las señales y sus resultados, publicados de forma que **no se pueden maquillar después**.

## Cómo se garantiza
1. **Sello antes del pitazo.** Por cada señal se publica `SHA-256(señal + sal)`, donde la sal es un número secreto al azar.
   La huella no deja ver la apuesta, pero la fija: cualquier cambio daría otra huella.
2. **Revelado después del partido.** Se publican la señal completa y la sal. Cualquiera puede recalcular la huella.
3. **Cadena.** Cada línea de `bitacora.jsonl` incluye la huella de la anterior: borrar, reordenar o insertar
   líneas rompe la cadena.
4. **Hora independiente.** Cada actualización es un commit de GitHub; además los sellos se publican en un canal
   de Telegram (la hora la pone Telegram).

## Verificar
```
python verificar.py
```
Comprueba la cadena, que cada revelado coincide con su sello, que el sello es anterior al pitazo, y recalcula
el CLV y el rendimiento. No necesita nada aparte de Python 3.

## Qué se mide
- **CLV** (closing line value) contra el cierre de Pinnacle sin comisión: la medida estándar de si una apuesta tenía valor.
- **Rendimiento** a stake del sistema y a stake fijo.
- Las pistas se miden por separado (casas colombianas vs. Pinnacle en papel) para ver qué funciona y qué no.


## Fuente de las cuotas y gráficas del mercado
Las cuotas de referencia son de **Pinnacle** (el mercado con más dinero y menos margen; se usa como precio justo), tomadas por la API
de OddsPapi y guardadas por el sistema cada pocos minutos desde que el partido aparece. Cada señal revelada trae:
- `graficas/sello_N.png`: cómo se movió la probabilidad justa (sin margen) de los tres resultados, con la hora del sello, la cuota tomada y el pitazo.
- `datos/sello_N.csv`: todas las fotos guardadas (hora UTC y de Colombia, probabilidad y cuota justa), para que rehagas la gráfica y el CLV.
Para comprobar el cierre con una fuente independiente puedes buscar el partido en un archivo histórico de cuotas (por ejemplo OddsPortal,
que muestra la cuota de cierre de Pinnacle de partidos ya jugados). Los enlaces a eventos de una casa dejan de funcionar cuando el partido
termina, por eso aquí se guardan los datos mismos. Pinnacle no tiene licencia en Colombia: aparece solo como referencia de precio.
Solo +18 · Juega con responsabilidad.
