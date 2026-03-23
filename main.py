import yfinance as yf
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def get_data():
    """Gets data from yahoo finance."""

    crypto_list = [('BTC-USD', 'Bitcoin'), ('ETH-USD', 'Ethereum'), ('XRP-USD', 'Ripple')]
    all_data = []
    for ticker, name in crypto_list:
        crypto = yf.Ticker(ticker)
        data = crypto.history(period='1y')
        data['Name'] = name
        all_data.append(data)
    pd.concat(all_data).to_csv('crypto_data.csv')

def load_data():
    """Creates a separate dataset for each cryptocurrency. """

    df = pd.read_csv('crypto_data.csv', index_col='Date', parse_dates=True)
    btc = df[df['Name'] == 'Bitcoin']
    eth = df[df['Name'] == 'Ethereum']
    xrp = df[df['Name'] == 'Ripple']
    coins = [(btc, 'BTC'), (eth, 'ETH'), (xrp, 'XRP')]
    return df, coins

def calculate_return(data):
    """Calculates percentage return relative to first day."""

    return (data['Close'] /data['Close'].iloc[0] - 1) *100

def plot_returns(coins):
    """Plots percentage returns over the last 12 months"""

    plt.title('Cryptocurrency Returns - Last 12 Months')
    plt.xlabel('Date')
    plt.ylabel('Return (%)')
    plt.axhline(y=0, color='black', linestyle='--')
    plt.grid(True)
    for coin,label in coins:
        plt.plot(coin.index, calculate_return(coin), label = label)
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('returns.png', bbox_inches='tight')
    plt.show()

def calculate_volatility(data):
    """Calculates volatility from last 12 months in %"""

    return (data['Close'].std() /data['Close'].mean()) * 100

def plot_volatility(coins):
    """Plots volatility as percentage for each cryptocurrency"""

    plt.title('Volatility - Last 12 Months')
    plt.xlabel('Cryptocurrency')
    plt.ylabel('Volatility - (%)')
    plt.grid(True, axis='y')
    for coin,label in coins:
        plt.bar(label, round(calculate_volatility(coin), 2))
    plt.tight_layout()
    plt.savefig('volatility.png', bbox_inches='tight')
    plt.show()

def correlation(df):
    """Creates a correlation matrix"""

    table = pd.pivot_table(df, index='Date', columns='Name', values='Close')
    table_cor = table.corr()
    sns.heatmap(table_cor, annot=True, fmt='.2f')
    plt.title('Correlation Matrix')
    plt.tight_layout()
    plt.savefig('correlation.png', bbox_inches='tight')
    plt.show()

def export_report(coins):
    """Exports data to Excel with separate sheet for each cryptocurrency."""

    with pd.ExcelWriter('crypto_report.xlsx') as writer:
        for coin, label in coins:
            coin.index = coin.index.tz_localize(None)
            coin.index = coin.index.strftime('%Y-%m-%d')
            coin = coin.drop("Name", axis = 'columns')
            coin.to_excel(writer, sheet_name=label)

if __name__ == "__main__":
    if not os.path.exists('crypto_data.csv'):
        get_data()
    df, coins = load_data()
    plot_returns(coins)
    plot_volatility(coins)
    correlation(df)
    export_report(coins)
