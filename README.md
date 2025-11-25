# Udacity AI for Trading Nanodegree

This repository contains course materials, projects, and notes for the [Udacity AI for Trading Nanodegree Program](https://www.udacity.com/enrollment/nd881).

## Course Overview

The AI for Trading Nanodegree program teaches you to build trading strategies using AI and machine learning. You'll learn to:

- Analyze stock data using statistical methods
- Build and backtest trading strategies
- Apply machine learning techniques (supervised, unsupervised, reinforcement learning)
- Optimize portfolios and manage risk
- Process financial statements and news data using NLP

## Repository Structure

```
├── project/              # Course projects (8 projects total)
│   ├── project_1/       # Basic trading strategy
│   ├── project_2/       # Advanced trading strategies
│   ├── project_3/       # Smart Beta and Portfolio Optimization
│   ├── project_4/       # Multi-factor Models
│   ├── project_5/       # NLP Analysis of Financial Statements
│   ├── project_6/       # Sentiment Analysis
│   ├── project_7/       # Advanced NLP
│   └── project_8/       # Combining Signals for Enhanced Alpha
│
├── quiz/                # Lesson quizzes and exercises
│   ├── m1_quant_basics/           # Module 1: Quantitative Basics
│   ├── m2_advanced_quants/        # Module 2: Advanced Quantitative Methods
│   ├── m3_funds_etfs_portfolio_optimization/  # Module 3: Portfolio Optimization
│   ├── m4_multifactor_models/     # Module 4: Multifactor Models
│   ├── m5_financial_statements/  # Module 5: Financial Statements & NLP
│   ├── m7/                        # Module 7: Advanced Topics
│   └── m8/                        # Module 8: Optimization
│
├── workflow-notes/      # AI Workflows in Trading exercises
│   ├── l1-introduction-to-ai-workflows-in-trading_Exercise1.ipynb
│   ├── l2-unsupervised-learning_Exercise1.ipynb
│   ├── l2-unsupervised-learning_Exercise2.ipynb
│   ├── l3-supervised-learning-regression_Exercise1.ipynb
│   ├── l3-supervised-learning-regression_Exercise2.ipynb
│   ├── l4-supervised-learning-classification_Exercise1.ipynb
│   ├── l4-supervised-learning-classification_Exercise2.ipynb
│   ├── l5-reinforcement-learning_Exercise1.ipynb
│   ├── l5-reinforcement-learning_Production_Ready.ipynb  # Production-ready RL implementation
│   └── README.md        # Detailed lesson descriptions
│
├── shared/              # Shared utility functions
│   ├── func_lib.py     # Backward compatibility shim
│   └── util/           # Modular utility functions
│       ├── create_hist_prices.py      # Download S&P 500 historical prices
│       ├── compute_returns.py         # Calculate momentum-based returns
│       ├── compute_BM_Perf.py         # Benchmark performance metrics
│       ├── compute_strat_perf.py      # Strategy performance evaluation
│       ├── calculate_rsi.py           # Relative Strength Index
│       ├── find_elbow_point.py        # K-means elbow method
│       └── plot_optimal_cluster_point.py  # Cluster visualization
│
├── pyproject.toml       # Python project configuration and dependencies
├── run.sh               # Helper script for running notebooks
└── README.md           # This file
```

## Getting Started

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager (recommended) or pip
- Jupyter Notebook or JupyterLab

### Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd udacity--ai-trading-strategies
   ```

2. **Install dependencies using uv (recommended):**
   ```bash
   uv sync
   ```

   Or using pip:
   ```bash
   pip install -e .
   ```

3. **Start Jupyter:**
   ```bash
   jupyter notebook
   # or
   jupyter lab
   ```

### Key Dependencies

- **Data & Finance**: `yfinance`, `pandas`, `numpy`
- **Machine Learning**: `scikit-learn`, `torch` (PyTorch), `gymnasium`
- **Visualization**: `matplotlib`, `plotly`
- **Quantitative Finance**: `alphalens-reloaded`, `zipline-reloaded`, `cvxpy`
- **NLP**: `nltk`
- **Statistics**: `statsmodels`, `scipy`

See `pyproject.toml` for the complete list.

## Course Content

### Projects

The course includes 8 hands-on projects:

1. **Project 1**: Trading with Momentum
2. **Project 2**: Breakout Strategy
3. **Project 3**: Smart Beta and Portfolio Optimization
4. **Project 4**: Multi-factor Model
5. **Project 5**: NLP on Financial Statements
6. **Project 6**: Sentiment Analysis
7. **Project 7**: Advanced NLP
8. **Project 8**: Combining Signals for Enhanced Alpha

Each project directory contains:
- `project_X_starter.ipynb`: Starter notebook with instructions
- `project_helper.py`: Helper functions
- `project_tests.py`: Test suite for validation

### Workflow Notes

The `workflow-notes/` directory contains comprehensive exercises on applying AI/ML to trading:

- **Lesson 1**: Introduction to AI Workflows - Data preparation and backtesting
- **Lesson 2**: Unsupervised Learning - Clustering and PCA
- **Lesson 3**: Supervised Learning (Regression) - Predicting returns
- **Lesson 4**: Supervised Learning (Classification) - Predicting direction
- **Lesson 5**: Reinforcement Learning - Q-learning and DQN for trading

See `workflow-notes/README.md` for detailed descriptions of each lesson.

### Production-Ready RL Implementation

The `l5-reinforcement-learning_Production_Ready.ipynb` notebook includes a production-ready reinforcement learning trading system with:

- Deep Q-Network (DQN) implementation
- Rich state representation (multiple technical indicators)
- Portfolio-based rewards (Sharpe ratio, cumulative returns)
- Transaction costs modeling
- Decision tracking and analysis
- Comprehensive visualization

## Shared Utilities

The `shared/util/` directory contains reusable functions for:

- **Data Collection**: Downloading S&P 500 historical prices
- **Returns Calculation**: Computing momentum-based returns
- **Performance Metrics**: CAGR, Sharpe ratio, drawdown
- **Technical Indicators**: RSI calculation
- **Clustering**: Elbow method and visualization

Import utilities in your notebooks:
```python
from shared.util import create_hist_prices, compute_returns, calculate_rsi
```

## Usage Examples

### Basic Trading Strategy

```python
from shared.util import create_hist_prices, compute_returns, compute_strat_perf

# Load data
prices = create_hist_prices(start_date='2010-01-01', end_date='2020-01-01')

# Compute returns
returns = compute_returns(prices, list_of_momentums=[1, 5, 10, 20])

# Define strategy
def trading_strategy(rsi):
    return 1 if rsi < 65 else 0

# Evaluate performance
cum_returns, calendar_returns = compute_strat_perf(
    returns, cum_returns, calendar_returns, trading_strategy, 'RSI'
)
```

### Reinforcement Learning Trading

See `workflow-notes/l5-reinforcement-learning_Production_Ready.ipynb` for a complete RL trading system with DQN, portfolio management, and decision tracking.

## Course Modules

The course is organized into modules covering:

1. **Quantitative Basics**: Stock prices, returns, momentum trading
2. **Advanced Quantitative Methods**: Regression, volatility, pairs trading
3. **Portfolio Optimization**: Risk, return, optimization techniques
4. **Multifactor Models**: Factor models, PCA, regularization
5. **Financial Statements & NLP**: Processing 10-K filings, sentiment analysis
6. **Advanced Topics**: Time series, advanced optimization
7. **Optimization**: Transaction costs, advanced portfolio optimization

## Contributing

This is a personal learning repository for the Udacity AI for Trading Nanodegree. Feel free to fork and adapt for your own learning!

## Resources

- [Udacity Course Page](https://www.udacity.com/enrollment/nd881)
- [Workflow Notes README](workflow-notes/README.md) - Detailed lesson descriptions
- [Shared Utilities Documentation](shared/util/) - Function documentation

## License

This repository contains course materials from Udacity's AI for Trading Nanodegree program. Please refer to Udacity's terms of service for usage rights.

## Notes

- The repository uses `uv` for dependency management (modern Python package manager)
- Python 3.10+ is required
- Some dependencies (like `zipline-reloaded`) have Python version restrictions
- The `shared/util/` functions have been refactored for better organization and maintainability

