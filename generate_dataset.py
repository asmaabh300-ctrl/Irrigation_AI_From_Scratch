
import random
import csv

from fault_simulator import normal_condition, all_scenarios


# ==========================================
# DATASET GENERATION SETTINGS
# ==========================================

SAMPLES_PER_CLASS = 200

dataset = []


# ==========================================
# FUNCTION: ADD SMALL MEASUREMENT VARIATIONS
# ==========================================

def vary_measurements(condition):

    new_condition = {}

    for feature, value in condition.items():

        if isinstance(value, (int, float)):

            # Binary states remain unchanged
            if feature in [
                "Commande_Vanne",
                "Position_Vanne",
                "Commande_Injection",
                "Commande_Regulateur",
                "Etat_Alimentation_Regulateur",
                "Etat_Bouton_Manuel"
            ]:
                new_condition[feature] = value

            else:
                variation = random.uniform(-0.05, 0.05) * abs(value)
                new_value = value + variation

                new_condition[feature] = round(new_value, 2)

        else:
            new_condition[feature] = value

    return new_condition


# ==========================================
# GENERATE NORMAL SAMPLES
# ==========================================

for i in range(SAMPLES_PER_CLASS):

    sample = vary_measurements(normal_condition)

    sample["Label"] = "Fonctionnement_Normal"

    dataset.append(sample)


# ==========================================
# GENERATE FAULT SAMPLES
# ==========================================

for scenario_id, condition, label in all_scenarios:

    for i in range(SAMPLES_PER_CLASS):

        sample = vary_measurements(condition)

        sample["Label"] = label

        dataset.append(sample)


# ==========================================
# SHUFFLE DATASET
# ==========================================

random.shuffle(dataset)


# ==========================================
# SAVE DATASET TO CSV
# ==========================================

columns = list(normal_condition.keys()) + ["Label"]

with open("dataset_irrigation_large.csv", "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()

    writer.writerows(dataset)


# ==========================================
# DISPLAY RESULTS
# ==========================================

print("\n========== LARGE DATASET CREATED ==========")

print("Total scenarios:", len(dataset))
print("Total features:", len(normal_condition))
print("Number of classes:", len(all_scenarios) + 1)

print("Samples per class:", SAMPLES_PER_CLASS)

print("Dataset file: dataset_irrigation_large.csv")
