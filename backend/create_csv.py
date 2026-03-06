import pandas as pd

fake = pd.DataFrame({
    "text": [
        "Shocking miracle cure discovered scientists hate it",
        "Aliens landed in my backyard yesterday",
        "Secret government mind control experiment revealed",
        "You won a million dollars click here now",
        "Breaking celebrity cloned in secret lab"
    ]
})

real = pd.DataFrame({
    "text": [
        "Government releases annual economic report",
        "Scientists publish new climate change research",
        "New education policy announced by ministry",
        "Health department issues vaccination guidelines",
        "Space agency launches satellite successfully"
    ]
})

fake.to_csv("Fake.csv", index=False)
real.to_csv("True.csv", index=False)

print("CSV files created successfully with data!")