import sklearn

from src.recommend import aviso_version_sklearn


def test_sin_aviso_si_la_version_coincide_o_no_se_registro():
    assert aviso_version_sklearn({"sklearn": sklearn.__version__}) is None
    # Los modelos guardados antes de registrar la versión no traen la clave.
    assert aviso_version_sklearn({"tipo": "reglas"}) is None


def test_aviso_si_la_version_de_sklearn_cambio():
    aviso = aviso_version_sklearn({"sklearn": "0.0.1"})
    assert "0.0.1" in aviso and sklearn.__version__ in aviso and "módulo 7" in aviso
