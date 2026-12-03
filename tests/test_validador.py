from rutilang import analizar, validar


def errores(texto):
    return [e.mensaje for e in validar(analizar(texto))]


def test_rutina_correcta_no_tiene_errores():
    assert errores('rutina "X" { dia lunes { ejercicio "A" series 3 reps 10 descanso 60s } }') == []


def test_dia_repetido():
    msgs = errores('rutina "X" {\n dia lunes { ejercicio "A" series 1 reps 1 }\n'
                   ' dia lunes { ejercicio "B" series 1 reps 1 } }')
    assert len(msgs) == 1 and "repetido" in msgs[0] and "línea 2" in msgs[0]


def test_series_en_cero():
    assert "series" in errores('rutina "X" { dia lunes { ejercicio "A" series 0 reps 8 } }')[0]


def test_reps_en_cero():
    assert "repeticiones" in errores('rutina "X" { dia lunes { ejercicio "A" series 3 reps 0 } }')[0]


def test_descanso_en_cero():
    assert "descanso" in errores('rutina "X" { dia lunes { ejercicio "A" series 3 reps 8 descanso 0s } }')[0]


def test_nombres_vacios():
    msgs = errores('rutina "" { dia lunes { ejercicio " " series 3 reps 8 } }')
    assert len(msgs) == 2


def test_reporta_todos_los_errores_a_la_vez():
    assert len(errores('rutina "X" { dia lunes { ejercicio "A" series 0 reps 0 } }')) == 2


def test_descanso_negativo():
    assert "descanso" in errores('rutina "X" { dia lunes { ejercicio "A" series 3 reps 8 descanso -30s } }')[0]
