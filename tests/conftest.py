import pytest

@pytest.fixture(scope="session")
def api_base_url():
    return "https://parallelum.com.br/fipe/api/v1/carros/marcas/"