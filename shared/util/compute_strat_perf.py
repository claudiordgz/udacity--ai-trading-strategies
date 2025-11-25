"""Compute strategy performance metrics."""
import pandas as pd
import matplotlib.pyplot as plt


def compute_strat_perf(total_returns, cum_returns, calendar_returns, trading_strategy, model_name):
    """Compute strategy performance metrics including CAGR and Sharpe ratio.
    
    Args:
        total_returns: DataFrame with returns data
        cum_returns: DataFrame with cumulative returns
        calendar_returns: DataFrame with calendar returns
        trading_strategy: Function to transform model predictions to positions
        model_name: Name of the model column in total_returns
    
    Returns:
        tuple: (cum_returns, calendar_returns) DataFrames with strategy performance
    """
    # Apply trading strategy to each RSI value
    total_returns['Position'] = total_returns[model_name].transform(trading_strategy)
    # Create Returns for each Trade
    total_returns[f'{model_name}_Return'] = total_returns['F_1_d_returns'] * total_returns['Position']
    
    # Compute the daily mean of all stocks. This will be our equal weighted benchmark
    daily_mean = pd.DataFrame(total_returns.loc[:, f'{model_name}_Return'].groupby(level='Date').mean())
    
    # Convert daily returns to cumulative returns
    cum_returns.loc[:, f'{model_name}_Return'] = pd.DataFrame((daily_mean[[f'{model_name}_Return']] + 1).cumprod())

    # Plotting the cumulative returns
    cum_returns.plot()
    
    # Customizing the plot
    plt.title('Cumulative Returns Over Time', fontsize=16, fontweight='bold')
    plt.xlabel('Date', fontsize=14)
    plt.ylabel('Cumulative Return', fontsize=14)
    plt.grid(True)
    plt.xticks(rotation=45)
    plt.legend(title_fontsize='13', fontsize='11')
    
    # Display the plot
    plt.show()
    
    # Calculate the number of years in the dataset
    number_of_years = len(daily_mean) / 252  # Assuming 252 trading days in a year
    
    ending_value = cum_returns[f'{model_name}_Return'].iloc[-1]
    beginning_value = cum_returns[f'{model_name}_Return'].iloc[1]
    
    ratio = ending_value / beginning_value
    # Compute the Compound Annual Growth Rate (CAGR)
    cagr = round((ratio ** (1 / number_of_years) - 1) * 100, 2)
    
    print(f'The CAGR is: {cagr}%')
    
    # Compute the Sharpe Ratio by annualizing the daily mean and the daily std
    average_daily_return = daily_mean[[f'{model_name}_Return']].describe().iloc[1, :] * 252
    stand_dev_dail_return = daily_mean[[f'{model_name}_Return']].describe().iloc[2, :] * pow(252, 1/2)
    
    # Compute the Sharpe Ratio and print it out
    sharpe = average_daily_return / stand_dev_dail_return
    
    print(f'Sharpe Ratio of Strategy: {round(sharpe.iloc[0], 2)}')
    
    ann_returns = (pd.DataFrame((daily_mean[f'{model_name}_Return'] + 1).groupby(daily_mean.index.get_level_values(0).year).cumprod()) - 1) * 100
    
    calendar_returns.loc[:, f'{model_name}_Return'] = pd.DataFrame(ann_returns[f'{model_name}_Return'].groupby(daily_mean.index.get_level_values(0).year).last())
    
    calendar_returns.plot.bar(rot=30, legend='top_left')
    return cum_returns, calendar_returns

