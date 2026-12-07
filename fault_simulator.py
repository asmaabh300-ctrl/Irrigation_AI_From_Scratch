
# ==========================================
# IRRIGATION SYSTEM - FAULT SIMULATOR
# ==========================================

# 1. NORMAL OPERATING CONDITION

normal_condition = {
    "Niveau_Eau": 80,
    "Debit_Eau": 15,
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
    "Mesure_Pression_Source": 3,
    "Consigne_Pression": 3
}


# ==========================================
# 2. FAULT SCENARIOS
# ==========================================

# Scenario 1: Low Water Level
fault_condition_1 = normal_condition.copy()
fault_condition_1.update({
    "Niveau_Eau": 10,
    "Debit_Eau": 5,
    "Mesure_Pression_Source": 1
})
label_1 = "Niveau_Eau_Bas"


# Scenario 2: Empty Water Source
fault_condition_2 = normal_condition.copy()
fault_condition_2.update({
    "Niveau_Eau": 0,
    "Debit_Eau": 0,
    "Mesure_Pression_Source": 0
})
label_2 = "Source_Vide"


# Scenario 3: Source Pressure Problem
fault_condition_3 = normal_condition.copy()
fault_condition_3.update({
    "Niveau_Eau": 80,
    "Mesure_Pression_Source": 1,
    "Debit_Eau": 8
})
label_3 = "Pression_Source"


# Scenario 4: Pressure Regulation Loss
fault_condition_4 = normal_condition.copy()
fault_condition_4.update({
    "Mesure_Pression_Source": 3,
    "Pression_Amont": 3,
    "Pression_Aval": 1,
    "Consigne_Pression": 3
})
label_4 = "Perte_Reglage_Pression"

# Scenario 5: Closed Valve
fault_condition_5 = normal_condition.copy()
fault_condition_5.update({
    "Commande_Vanne": 0,
    "Position_Vanne": 0,
    "Debit_Eau": 0
})
label_5 = "Valve_Fermee"

# Scenario 6: Stuck Valve
fault_condition_6 = normal_condition.copy()
fault_condition_6.update({
    "Commande_Vanne": 1,
    "Position_Vanne": 0,
    "Debit_Eau": 0
})
label_6 = "Valve_Grippee"




# Scenario 7: Valve Defect
fault_condition_7 = normal_condition.copy()
fault_condition_7.update({
    "Commande_Vanne": 1,
    "Position_Vanne": 0,
    "Debit_Eau": 2
})
label_7 = "Valve_Defaut"


# Scenario 8: Pump Without Voltage
fault_condition_8 = normal_condition.copy()
fault_condition_8.update({
    "Tension_Electrique": 0,
    "Courant_Electrique": 0,
    "Vitesse_Pompe": 0,
    "Debit_Eau": 0
})
label_8 = "Pompe_Pas_Tension"


# Scenario 9: Insufficient Pump Current
fault_condition_9 = normal_condition.copy()
fault_condition_9.update({
    "Tension_Electrique": 220,
    "Courant_Electrique": 0.5,
    "Vitesse_Pompe": 700,
    "Debit_Eau": 6
})
label_9 = "Pompe_Courant_Insuffisant"


# Scenario 10: Mechanical Pump Fault
fault_condition_10 = normal_condition.copy()
fault_condition_10.update({
    "Tension_Electrique": 220,
    "Courant_Electrique": 3.5,
    "Vitesse_Pompe": 1000,
    "Vibration_Pompe": 8,
    "Debit_Eau": 8
})
label_10 = "Pompe_Mecanique"


# Scenario 11: Electrical Pump Fault
fault_condition_11 = normal_condition.copy()
fault_condition_11.update({
    "Tension_Electrique": 220,
    "Courant_Electrique": 4,
    "Vitesse_Pompe": 1200,
    "Vibration_Pompe": 3,
    "Debit_Eau": 9
})
label_11 = "Pompe_Electrique"


# Scenario 12: Stuck Pump
fault_condition_12 = normal_condition.copy()
fault_condition_12.update({
    "Tension_Electrique": 220,
    "Courant_Electrique": 4,
    "Vitesse_Pompe": 0,
    "Vibration_Pompe": 8,
    "Debit_Eau": 0
})
label_12 = "Pompe_Grippee"


# Scenario 13: Blocked Filter
fault_condition_13 = normal_condition.copy()
fault_condition_13.update({
    "Debit_Eau": 5,
    "Pression_Differentielle_Filtre": 2,
    "Turbidite_Eau": 5
})
label_13 = "Filtre_Bouche"


# Scenario 14: Broken Filter
fault_condition_14 = normal_condition.copy()
fault_condition_14.update({
    "Debit_Eau": 18,
    "Pression_Differentielle_Filtre": 0.1,
    "Turbidite_Eau": 20
})
label_14 = "Filtre_Casse"


# Scenario 15: Water Treatment Failure
fault_condition_15 = normal_condition.copy()
fault_condition_15.update({
    "Turbidite_Eau": 25,
    "pH_Eau": 5
})
label_15 = "Traitement_Eau_Defaillant"


# Scenario 16: Nutrient Dosing Failure
fault_condition_16 = normal_condition.copy()
fault_condition_16.update({
    "Commande_Injection": 1,
    "Debit_Injection": 0,
    "Concentration_Nutriments": 20
})
label_16 = "Dosage_Nutris_Defaillant"


# Scenario 17: Broken Pressure Regulator
fault_condition_17 = normal_condition.copy()
fault_condition_17.update({
    "Pression_Amont": 3,
    "Pression_Aval": 0.5,
    "Commande_Regulateur": 2
})
label_17 = "Regulateur_Casse"


# Scenario 18: Blocked Pressure Regulator
fault_condition_18 = normal_condition.copy()
fault_condition_18.update({
    "Pression_Amont": 3,
    "Pression_Aval": 3,
    "Commande_Regulateur": 2
})
label_18 = "Regulateur_Bloque"


# Scenario 19: Regulator Without Electrical Supply
fault_condition_19 = normal_condition.copy()
fault_condition_19.update({
    "Etat_Alimentation_Regulateur": 0,
    "Pression_Amont": 3,
    "Pression_Aval": 1
})
label_19 = "Regulateur_Pas_Alim_Elec"


# Scenario 20: Regulator Manual Button
fault_condition_20 = normal_condition.copy()
fault_condition_20.update({
    "Etat_Bouton_Manuel": 1,
    "Pression_Amont": 3,
    "Pression_Aval": 1
})
label_20 = "Regulateur_Bouton_Manuel"


# ==========================================
# 3. COLLECT ALL SCENARIOS
# ==========================================

all_scenarios = [
    (1, fault_condition_1, label_1),
    (2, fault_condition_2, label_2),
    (3, fault_condition_3, label_3),
    (4, fault_condition_4, label_4),
    (5, fault_condition_5, label_5),
    (6, fault_condition_6, label_6),
    (7, fault_condition_7, label_7),
    (8, fault_condition_8, label_8),
    (9, fault_condition_9, label_9),
    (10, fault_condition_10, label_10),
    (11, fault_condition_11, label_11),
    (12, fault_condition_12, label_12),
    (13, fault_condition_13, label_13),
    (14, fault_condition_14, label_14),
    (15, fault_condition_15, label_15),
    (16, fault_condition_16, label_16),
    (17, fault_condition_17, label_17),
    (18, fault_condition_18, label_18),
    (19, fault_condition_19, label_19),
    (20, fault_condition_20, label_20)
]


# ==========================================
# 4. DISPLAY RESULTS
# ==========================================

if __name__ == "__main__":

    print("\n========== NORMAL CONDITION ==========")
    print(normal_condition)

    print("\n========== ALL FAULT SCENARIOS ==========")

    for scenario_id, condition, label in all_scenarios:
        print(f"\nScenario {scenario_id}: {label}")
        print(condition)

    print("\nTotal fault scenarios:", len(all_scenarios))
    print("Simulation completed successfully.")



