[![FanTeam NBA · Error medio · sin el cero](portada.svg)](https://caillou77.github.io/CAILLOU77/#analisis)

[![Pruebas](https://github.com/CAILLOU77/Fanteam-nba/actions/workflows/validacion.yml/badge.svg)](https://github.com/CAILLOU77/Fanteam-nba/actions/workflows/validacion.yml) · [Portafolio](https://caillou77.github.io/CAILLOU77/#analisis) · [English](https://caillou77.github.io/CAILLOU77/en.html)

# FanTeam NBA · Evaluación de proyecciones con SQL

¿Cuánto se aleja una proyección del resultado registrado? Este ejercicio compara nueve registros ficticios de tres jugadores en SQLite. La consulta incluye los datos para que puedas repetir el análisis sin descargar archivos externos.

## Reproducir

Con SQLite instalado, ejecuta en la carpeta del proyecto:

```sh
sqlite3 -header -column :memory: < evaluacion.sql
```

También puedes copiar [la consulta completa](evaluacion.sql) en un editor de SQLite.

| Jugador | Evaluados | Pendientes | Error absoluto medio | Sesgo |
| --- | ---: | ---: | ---: | ---: |
| B | 2 | 1 | 1.00 | 0.00 |
| A | 3 | 0 | 2.67 | 0.00 |
| C | 2 | 1 | 3.50 | −2.50 |

## Interpretación

A y B tienen sesgo cero, aunque sus errores son distintos. Para A, los errores de +4 y −4 se cancelan al promediarlos con el tercer resultado exacto. Al tomar el valor absoluto antes de promediar, la diferencia típica es de 2.67 puntos.

El sesgo se calcula como resultado menos proyección. Un valor negativo indica que las proyecciones fueron demasiado altas en promedio. La muestra es ilustrativa y demasiado pequeña para evaluar jugadores reales.

## Controles de calidad

- Un resultado de cero cuenta como observación. Solo los valores `NULL` quedan pendientes.
- Si se sustituye el cero de C por `NULL`, queda un resultado evaluado para C con error absoluto de 1.
- Si faltan todos los resultados de B, sus dos métricas quedan en `NULL` y aparece al final de la tabla.

## Repetir las pruebas sin instalar SQLite por separado

Con Python 3.10 o superior, desde la raíz del repositorio:

```sh
python3 -m unittest -v
```

[Cuatro pruebas](test_evaluacion.py) ejecutan la consulta en memoria. Cubren el orden de los resultados, la diferencia entre cero y un valor ausente, el caso sin observaciones y el sesgo nulo con error distinto de cero.

[Ver ejecuciones en GitHub Actions](https://github.com/CAILLOU77/Fanteam-nba/actions/workflows/validacion.yml)


## English overview

Run the self-contained SQLite query in evaluacion.sql. A zero counts as an observed score. A missing result stays out of the denominator. The three players are fictional.
