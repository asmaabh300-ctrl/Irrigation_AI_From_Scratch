# AI-Based Irrigation System Fault Diagnosis

---

## 1. Project Overview

This project is an experimental Machine Learning application using an irrigation system as a case study.

The main objective is to learn how to develop and train an Artificial Intelligence model capable of identifying system faults based on simulated technical measurements.

## 2. Project Objectives

- Develop a Fault Tree.
- Identify the necessary system measurements.
- Simulate different fault scenarios.
- Generate a dataset.
- Train a Machine Learning model.
- Evaluate the model's performance.
- Test the model using new scenarios.

## 3. Fault Tree Analysis

A Fault Tree was developed to represent the main system failure and its possible causes.

It includes different components, such as:

- Water source
- Valves
- Pump
- Filter
- Pressure regulator

Logical gates (AND / OR) were used to represent relationships between failure events.

## 4. Features and Measurements

A total of 22 features were defined to represent the technical measurements of the irrigation system.

These include:

- Water level
- Water flow
- Electrical voltage
- Electrical current
- Water pressure
- Soil moisture
- Pump speed
- Vibration
- Valve position
- Other technical parameters

The measurements were simulated and were not collected from real sensors.

## 5. Dataset Generation

The dataset was generated using Python-based fault simulations.

**Dataset characteristics:**

- Total samples: 4,200
- Number of features: 22
- Number of classes: 21
- Fault classes: 20
- Normal operating class: 1

Each sample represents a simulated operating condition associated with a corresponding fault label.

## 6. Machine Learning Model

**Algorithm:** Random Forest Classifier

The dataset was divided into:

- 80% for training.
- 20% for testing.

The model learned the relationship between the technical measurements (Features) and the corresponding fault labels (Classes).

## 7. Model Evaluation

The first evaluation achieved an accuracy of 94.05%.

After identifying and correcting two valve-fault simulation scenarios, the model was retrained.

The final internal test accuracy reached 100%.

This result is experimental and does not demonstrate reliable performance under real industrial conditions.

## 8. New Scenario Testing

The trained model was tested using four additional scenarios:

1. Normal Operation.
2. Low Water Level.
3. Closed Valve.
4. Stuck Valve.

The model produced the expected predictions for these four simulated scenarios.

## 9. Project Structure

| File | Description |
|---|---|
| `fault_tree.py` | Fault Tree structure |
| `fault_simulator.py` | Fault scenario simulation |
| `generate_dataset.py` | Dataset generation |
| `dataset_irrigation_large.csv` | Generated dataset |
| `train_model.py` | Model training and evaluation |
| `irrigation_fault_model.pkl` | Saved trained model |
| `test_new_scenarios.py` | Testing new scenarios |

## 10. Limitations

- The dataset contains simulated measurements, not real sensor data.
- The results depend on the assumptions used to generate the scenarios.
- The 100% accuracy applies only to the internal test dataset.
- Independent validation and real-world testing are still required.

## 11. Future Work

Future improvements may include:

- Using real sensor measurements.
- Developing more realistic fault scenarios.
- Testing the model under different operating conditions.
- Improving the model's diagnostic reliability.

---

**Technologies Used:** Python, Machine Learning, Random Forest, Fault Tree Analysis, Pandas, Scikit-learn.
