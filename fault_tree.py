# IRRIGATION SYSTEM
# BASIC FAULT EVENTS
basic_events = {

    "Source_Pressure": [
        "Niveau_Eau_Bas",
        "Source_Vide",
        "Pression_Source",
        "Perte_Reglage_Pression"
    ],

    "Valve": [
        "Valve_Fermee",
        "Valve_Grippee",
        "Valve_Defaut"
    ],

    "Pump": [
        "Pompe_Pas_Tension",
        "Pompe_Courant_Insuffisant",
        "Pompe_Mecanique",
        "Pompe_Electrique",
        "Pompe_Grippee"
    ],

    "Filter": [
        "Filtre_Bouche",
        "Filtre_Casse"
    ],

    "Injection": [
        "Traitement_Eau_Defaillant",
        "Dosage_Nutris_Defaillant"
    ],

    "Pressure_Regulator": [
        "Regulateur_Casse",
        "Regulateur_Bloque",
        "Regulateur_Pas_Alim_Elec",
        "Regulateur_Bouton_Manuel"
    ]
}

# 1. DISPLAY BASIC EVENTS
print("========== IRRIGATION FAULT EVENTS ==========")

total = 0

for category, events in basic_events.items():

    print(f"\n{category}:")

    for event in events:
        print("-", event)
        total += 1

print("\nTotal basic events:", total)


# 2. CREATE FAULT EVENTS FOR BOTH CHANNELS
channels = [
    "Canal_Secondaire",
    "Canal_Lateral"
]
all_fault_events = {}

for channel in channels:

    for category, events in basic_events.items():

        for event in events:

            event_name = f"{channel}_{event}"

            all_fault_events[event_name] = 0

# 3. DISPLAY CHANNEL FAULT VARIABLES
print("\n========== CHANNEL FAULT VARIABLES ==========")
for event, state in all_fault_events.items():

    print(event, "=", state)

print("\nTotal fault variables:", len(all_fault_events))

