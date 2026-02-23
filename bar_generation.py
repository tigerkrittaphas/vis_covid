import matplotlib.pyplot as plt
import pandas as pd

def read_data(file_path):
    data = pd.read_csv(file_path)
    return data

def create_bar_chart(data):

    month_year_ranges = [
        ("2020-01", "2020-09"),
        ("2020-10", "2021-06"),
        ("2021-07", "2022-03"),
        ("2022-04", "2022-9")
    ]

    data["date"] = pd.to_datetime(data["date"])
    data["month_year"] = data["date"].dt.strftime("%Y-%m")

    data["7d_ma"] = data["new_confirmed"].rolling(window=7).mean()

    # save the 7d_ma to a csv file
    print("Maximum and minimum of 7d_ma:", data["7d_ma"].max(), data["7d_ma"].min())

    # plot time series bar for each month
    for start, end in month_year_ranges:
        mask = (data["month_year"] >= start) & (data["month_year"] <= end)
        subset = data[mask]

        plt.figure(figsize=(10, 6))
        # plt.plot(subset["date"], subset["7d_ma"], color='red', label='7-Day Moving Average')
        plt.fill_between(subset["date"], subset["7d_ma"], color='red', alpha=0.5, label='Daily New Cases')
        plt.ylim(0, data["new_confirmed"].max() * 1.1)
        plt.axis("off")     
        plt.margins(0)
        plt.savefig(f"plots/bar_chart_{start}_{end}.svg", pad_inches=0, transparent=True)
        plt.close()
    
def main():
    data = read_data('COVID_US_cases.csv')
    create_bar_chart(data)
    
if __name__ == "__main__":
    main()