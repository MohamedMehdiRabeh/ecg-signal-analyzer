import pandas as pd

def preprocess(input_file, output_file):

    df = pd.read_csv(input_file)

    # Remove missing values
    df = df.dropna()

    # Create a new continuous index
    df["index"] = range(len(df))

    # Save cleaned dataset
    df.to_csv(output_file, index=False)

    return df