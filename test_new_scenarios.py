
import joblib
import pandas as pd

# Load the trained model
model = joblib.load("irrigation_fault_model.pkl")

# New test scenarios
test_scenarios = {

    "Test 1 - Normal Operation": {
        "Niveau_Eau": 78,
        "Debit_Eau": 14.5,
        "Tension_Electrique": 218,
        "Courant_Electrique": 2.4,
        "Humidite_Sol": 47,
        "Turbidite_Eau": 5.2,
        "Commande_Vanne": 1,
        "Position_Vanne": 1,
        "Vitesse_Pompe": 1480,
        "Vibration_Pompe": 2.1,
        "Pression_Differentielle_Filtre": 0.21,
        "pH_Eau": 7.1,
        "Concentration_Nutriments": 98,
        "Debit_Injection": 0.98,
        "Commande_Injection": 1,
        "Pression_Amont": 2.9,
        "Pression_Aval": 1.95,
        "Commande_Regulateur": 2,
        "Etat_Alimentation_Regulateur": 1,
        "Etat_Bouton_Manuel": 0,
        "Mesure_Pression_Source": 2.9,
        "Consigne_Pression": 3
    },

    "Test 2 - Low Water Level": {
        "Niveau_Eau": 10.2,
        "Debit_Eau": 5.1,
        "Tension_Electrique": 220,
        "Courant_Electrique": 2.5,
        "Humidite_Sol": 45,
        "Turbidite_Eau": 5,
        "Commande_Vanne": 1,
        "Position_Vanne": 1,
        "Vitesse_Pompe": 1500,
        "Vibration_Pompe": 2,
        "Pression_Differentielle_Filtre": 0.2,
        "pH_Eau": 7,
        "Concentration_Nutriments": 100,
        "Debit_Injection": 1,
        "Commande_Injection": 1,
        "Pression_Amont": 3,
        "Pression_Aval": 2,
        "Commande_Regulateur": 2,
        "Etat_Alimentation_Regulateur": 1,
        "Etat_Bouton_Manuel": 0,
        "Mesure_Pression_Source": 1,
        "Consigne_Pression": 3
    },

    "Test 3 - Closed Valve": {
        "Niveau_Eau": 80,
        "Debit_Eau": 0,
        "Tension_Electrique": 220,
        "Courant_Electrique": 2.5,
        "Humidite_Sol": 45,
        "Turbidite_Eau": 5,
        "Commande_Vanne": 0,
        "Position_Vanne": 0,
        "Vitesse_Pompe": 1500,
        "Vibration_Pompe": 2,
        "Pression_Differentielle_Filtre": 0.2,
        "pH_Eau": 7,
        "Concentration_Nutriments": 100,
        "Debit_Injection": 1,
        "Commande_Injection": 1,
        "Pression_Amont": 3,
        "Pression_Aval": 2,
        "Commande_Regulateur": 2,
        "Etat_Alimentation_Regulateur": 1,
        "Etat_Bouton_Manuel": 0,
        "Mesure_Pression_Source": 3,
        "Consigne_Pression": 3
    },

    "Test 4 - Stuck Valve": {
        "Niveau_Eau": 80,
        "Debit_Eau": 0,
        "Tension_Electrique": 220,
        "Courant_Electrique": 2.5,
        "Humidite_Sol": 45,
        "Turbidite_Eau": 5,
        "Commande_Vanne": 1,
        "Position_Vanne": 0,
        "Vitesse_Pompe": 1500,
        "Vibration_Pompe": 2,
        "Pression_Differentielle_Filtre": 0.2,
        "pH_Eau": 7,
        "Concentration_Nutriments": 100,
        "Debit_Injection": 1,
        "Commande_Injection": 1,
        "Pression_Amont": 3,
        "Pression_Aval": 2,
        "Commande_Regulateur": 2,
        "Etat_Alimentation_Regulateur": 1,
        "Etat_Bouton_Manuel": 0,
        "Mesure_Pression_Source": 3,
        "Consigne_Pression": 3
    }
}

print("\n========== NEW SCENARIOS TESTING ==========")

for scenario_name, measurements in test_scenarios.items():

    input_data = pd.DataFrame([measurements])

    prediction = model.predict(input_data)[0]
    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    print("\nScenario:", scenario_name)
    print("Predicted fault:", prediction)
    print("Model confidence:", round(confidence, 2), "%")

print("\nTesting completed.")
