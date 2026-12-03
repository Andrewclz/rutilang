# Ejemplos

| Archivo | Tipo | Resultado esperado |
|---|---|---|
| validos/ejemplo1_un_dia.rut | Válido | Aceptado sin errores |
| validos/ejemplo2_dos_dias.rut | Válido | Aceptado sin errores |
| validos/ejemplo3_tres_dias.rut | Válido | Aceptado sin errores |
| invalidos/ejemplo4_llave_sin_cerrar.rut | Error sintáctico | Rechazado: se esperaba `}` al final del archivo |
| invalidos/ejemplo5_dia_inexistente.rut | Error sintáctico | Rechazado en la línea 2: `lunez` no es un nombre de día válido |
| invalidos/ejemplo6_series_cero.rut | Error semántico | Rechazado en la línea 3: las series deben ser mayores que 0 |
