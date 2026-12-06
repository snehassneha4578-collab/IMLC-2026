x_values = [0, 1, 2, 3]
y_values = [1, 3.2, 4.8, 7]

def model_1(x):
    return 0.2*x**3 - 0.9*x**2 + 2.9*x + 1

def model_2(x):
    return 2*x + 1

models = {
    "M1": (model_1, [0.2, -0.9, 2.9]),
    "M2": (model_2, [0, 0, 2])
}

lambda_value = 1

for name, (model, coefficients) in models.items():
    predictions = [model(x) for x in x_values]
    errors = [actual - predicted for actual, predicted in zip(y_values, predictions)]
    squared_errors = [error**2 for error in errors]

    sse = sum(squared_errors)
    penalty = lambda_value * sum(c**2 for c in coefficients)
    score = sse + penalty

    print(f"\n{name}")
    print("Predictions:", predictions)
    print("Squared errors:", squared_errors)
    print("Sum of squared errors:", round(sse, 4))
    print("Regularization penalty:", round(penalty, 4))
    print("Final score J:", round(score, 4))
