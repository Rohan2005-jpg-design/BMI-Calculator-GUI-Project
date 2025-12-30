import matplotlib.pyplot as plt

def plot_bmi_trend(df):
    plt.figure()
    plt.plot(df["Date"], df["BMI"], marker='o')
    plt.title("BMI Trend")
    plt.xlabel("Date")
    plt.ylabel("BMI")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()
def plot_bmi_trend(name):
    pass
