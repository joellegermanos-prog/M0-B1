import pytest
from fastapi.testclient import TestClient
from app.main import app

# Initialisation du client de test FastAPI
client = TestClient(app)


# =====================================================================
# CAS 1 — Test valide (Code 200 + Vérification de la structure)
# =====================================================================
def test_predict_valid_case():
    """Vérifie qu'une requête avec des données valides renvoie un code 200

    et que la structure de la réponse respecte PredictionResponse.
    """
    # 1. Préparation d'un dictionnaire (payload) parfaitement conforme au schéma MachineInput
    valid_payload = {
        "type_machine": "compresseur",
        "age_machine_jours": 1500,
        "derniere_maintenance_jours": 45,
        "temperature_moyenne": 68.5,
        "vibration_moyenne": 3.2,
        "pression_moyenne": 7.8,
        "nb_incidents_3_mois": 2,
    }

    # 2.Utilisation du context manager pour charger le modèle Scikit-Learn (.joblib) via le lifespan
    with TestClient(app) as valid_client:
        # Envoi de la requête POST
        response = valid_client.post("/predict", json=valid_payload)
        
        # 3. Les assertions (Vérifications)
        assert response.status_code == 200
        
        json_data = response.json()
        assert "criticite" in json_data
        assert "probabilites" in json_data
        
        assert isinstance(json_data["criticite"], str)
        assert isinstance(json_data["probabilites"], dict)
# =====================================================================
# CAS 2 — Cas invalide -> Code 422 (Validation Pydantic)
# =====================================================================
def test_predict_invalid_machine_type():
    """Vérifie qu'un type de machine inconnu ou invalide provoque une erreur 422."""
    
    # 1. Préparation d'un payload avec une valeur de type_machine non autorisée
    invalid_payload = {
        "type_machine": "Joelle",  # "Joelle" est invalide
        "age_machine_jours": 500,
        "derniere_maintenance_jours": 10,
        "temperature_moyenne": 40.0,
        "vibration_moyenne": 1.5,
        "pression_moyenne": 4.0,
        "nb_incidents_3_mois": 0,
    }

    # 2. Envoi de la requête POST via le client standard
    # (Pas besoin de charger le modèle .joblib car Pydantic intercepte l'erreur en amont)
    response = client.post("/predict", json=invalid_payload)
    
    # 3. Assertion : On attend fermement un rejet avec le code HTTP 422
    assert response.status_code == 422


# =====================================================================
# CAS 2 — Test paramétré sur les 5 types de machines
# =====================================================================
@pytest.mark.parametrize(
    "machine_type", 
    ["pompe", "compresseur", "convoyeur", "presse", "four"]  # Les 5 types de ton schéma
)
def test_predict_all_machine_types(machine_type):
    """Vérifie que l'API répond correctement (200) pour les 5 types de machines."""
    
    # Le dictionnaire de données reçoit dynamiquement la valeur de "machine_type"
    payload = {
        "type_machine": machine_type,
        "age_machine_jours": 1000,
        "derniere_maintenance_jours": 30,
        "temperature_moyenne": 50.0,
        "vibration_moyenne": 2.0,
        "pression_moyenne": 6.0,
        "nb_incidents_3_mois": 1,
    }

    # On utilise TestClient avec le lifespan pour charger le modèle Scikit-Learn
    with TestClient(app) as param_client:
        response = param_client.post("/predict", json=payload)
        
        # On s'assure que chaque type de machine obtient un succès (200)
        assert response.status_code == 200