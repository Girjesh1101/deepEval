from fastapi.testclient import TestClient
from app.api.supplier_api import app

client = TestClient(app)


def test_china_manufactures_above_1b():

    response = client.get(
        "/suppliers/search",
        params = {
            "industry": "Mobile Components",
            "country": "China",
            "company_type": "Manufacturer",
            "minimum_revenue": 1000000000
        }
    )

    assert response.status_code == 200

    data = response.json()
    print()

    assert data["total"] == 1
    assert data["results"][0]["id"] == 1


def test_china_manufacturers():

    response =client.get(
        '/suppliers/search',
        params = {
            "country": "China",
            "company_type": "Manufacturer"
        }
    )  

    assert response.status_code == 200
    print("response", response.json())
    ids = [s["id"] for s in response.json()["results"]]  
    assert sorted(ids) == [1, 2, 5, 6]  




def test_indian_manufacturers():

    response = client.get(
        '/suppliers/search',
        params= {
            "country": 'India',
            'company_type': 'Manufacturer'
        }
    )

    assert response.status_code == 200

    ids = [s["id"] for s in response.json()["results"]]

    assert ids == [3]


def test_china_distrubtors():

    response = client.get(
        '/suppliers/search',
        params= {
            'country': 'China',
            'company_type': 'Distributor'
        }
    )

    assert response.status_code == 200

    data = response.json()

    ids = [ id["id"] for id in data.get("results")]

    assert sorted(ids) == [4, 8]


def test_no_matching_suppliers():

    response = client.get(
        '/suppliers/search',
            params= {
                'country': 'China',
                'company_type': 'Distributor',
                "minimum_revenue": 5000000000
            }
    )    

    assert response.status_code == 200
    assert response.json()["total"] == 0


def test_negative_revenue_returns_422():
    response = client.get(
        "/suppliers/search",
        params={"minimum_revenue": -5}
    )

    assert response.status_code == 422