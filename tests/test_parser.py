import pytest

from rutilang import ErrorSintactico, analizar

BASICA = '''rutina "Fuerza" {
  dia lunes {
    ejercicio "Sentadilla" series 4 reps 8 descanso 90s
    ejercicio "Press banca" series 3 reps 10
  }
  dia jueves {
    ejercicio "Peso muerto" series 3 reps 5 descanso 120s
  }
}'''


def test_construye_el_arbol_de_la_rutina():
    r = analizar(BASICA)
    assert r.nombre == "Fuerza"
    assert [d.nombre for d in r.dias] == ["lunes", "jueves"]
    sentadilla = r.dias[0].ejercicios[0]
    assert (sentadilla.nombre, sentadilla.series, sentadilla.reps, sentadilla.descanso) == (
        "Sentadilla", 4, 8, 90)


def test_descanso_es_opcional():
    assert analizar(BASICA).dias[0].ejercicios[1].descanso is None


def test_rechaza_llave_sin_cerrar():
    with pytest.raises(ErrorSintactico, match="final del archivo"):
        analizar('rutina "X" { dia lunes { ejercicio "A" series 1 reps 1 }')


def test_rechaza_dia_inexistente():
    with pytest.raises(ErrorSintactico) as e:
        analizar('rutina "X" {\n dia lunez { ejercicio "A" series 1 reps 1 } }')
    assert e.value.linea == 2 and "día de la semana" in e.value.mensaje


def test_rechaza_rutina_sin_dias():
    with pytest.raises(ErrorSintactico):
        analizar('rutina "X" { }')


def test_rechaza_dia_sin_ejercicios():
    with pytest.raises(ErrorSintactico):
        analizar('rutina "X" { dia lunes { } }')


def test_rechaza_orden_incorrecto_de_series_y_reps():
    with pytest.raises(ErrorSintactico, match="series"):
        analizar('rutina "X" { dia lunes { ejercicio "A" reps 1 series 1 } }')


def test_rechaza_texto_despues_del_final():
    with pytest.raises(ErrorSintactico):
        analizar('rutina "X" { dia lunes { ejercicio "A" series 1 reps 1 } } extra')


def test_archivo_vacio_da_aviso_sin_fallar():
    with pytest.raises(ErrorSintactico, match="Archivo vacío"):
        analizar("   \n# solo un comentario\n")


def test_rechaza_ejercicio_fuera_de_un_dia():
    with pytest.raises(ErrorSintactico, match="'dia'"):
        analizar('rutina "X" { ejercicio "A" series 1 reps 1 }')
