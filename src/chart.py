import matplotlib.pyplot as plt

def make_bar(df, column, out_path):
    plt.figure(figsize=(6,4))
    df[column].value_counts().plot(kind='bar')
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
