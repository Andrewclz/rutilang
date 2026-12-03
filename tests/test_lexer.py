import pytest

from rutilang import ErrorLexico, tokenizar


def tipos(texto):
    return [t.tipo for t in tokenizar(texto)]


def test_reconoce_palabras_clave_textos_y_numeros():
    assert tipos('ejercicio "Sentadilla" series 4 reps 8') == [
        "EJERCICIO", "TEXTO", "SERIES", "ENTERO", "REPS", "ENTERO", "FIN"]


def test_duracion_se_lee_como_un_solo_token():
    t = tokenizar("descanso 90s")[1]
    assert (t.tipo, t.valor) == ("DURACION", 90)


def test_nombre_de_dia():
    assert tokenizar("lunes")[0].tipo == "NOMBRE_DIA"


def test_texto_quita_las_comillas():
    assert tokenizar('"Press banca"')[0].valor == "Press banca"


def test_ignora_comentarios_y_espacios():
    assert tipos("# comentario\n   {  }") == ["LLAVE_ABRE", "LLAVE_CIERRA", "FIN"]


def test_guarda_linea_y_columna():
    t = tokenizar('\n  dia')[0]
    assert (t.linea, t.columna) == (2, 3)


def test_caracter_no_reconocido_da_error_con_linea():
    with pytest.raises(ErrorLexico) as e:
        tokenizar("rutina\n  @")
    assert (e.value.linea, e.value.columna) == (2, 3)


def test_texto_sin_cerrar_da_error():
    with pytest.raises(ErrorLexico, match="comillas"):
        tokenizar('rutina "Sin cierre')


def test_archivo_vacio_solo_tiene_fin():
    assert tipos("") == ["FIN"]


def test_numero_negativo_se_lee_para_que_lo_revise_el_validador():
    assert tokenizar("descanso -30s")[1].valor == -30
