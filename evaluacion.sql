-- Ejemplo autocontenido para SQLite. Todos los datos son ficticios.
-- Un valor real nulo indica que el resultado aún no se ha registrado.
WITH registros(jornada, jugador, proyeccion, real) AS (
    VALUES
        (1, 'A', 30.0, 34.0),
        (1, 'B', 24.0, 23.0),
        (1, 'C',  6.0,  0.0),
        (2, 'A', 28.0, 24.0),
        (2, 'B', 25.0, NULL),
        (2, 'C', 12.0, 13.0),
        (3, 'A', 31.0, 31.0),
        (3, 'B', 28.0, 29.0),
        (3, 'C', 14.0, NULL)
),
errores AS (
    SELECT jugador, real - proyeccion AS error
    FROM registros
)
SELECT jugador,
       COUNT(error) AS evaluados,
       COUNT(*) - COUNT(error) AS pendientes,
       ROUND(100.0 * COUNT(error) / COUNT(*), 1) AS cobertura_pct,
       ROUND(AVG(ABS(error)), 2) AS error_absoluto_medio,
       ROUND(AVG(error), 2) AS sesgo
FROM errores
GROUP BY jugador
ORDER BY error_absoluto_medio IS NULL, error_absoluto_medio, jugador;
