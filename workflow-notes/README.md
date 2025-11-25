# AI Workflows in Trading - Course Materials

This directory contains hands-on exercises covering different machine learning approaches applied to trading strategies. Each lesson builds upon fundamental concepts and applies them to real-world financial data.

## Overview

These notebooks provide a comprehensive introduction to applying artificial intelligence techniques in quantitative trading. The course progresses from basic data preparation and backtesting through unsupervised learning, supervised learning (both regression and classification), and finally reinforcement learning.

## Lesson Structure

### Lesson 1: Introduction to AI Workflows in Trading
**File:** `l1-introduction-to-ai-workflows-in-trading_Exercise1.ipynb`

**What it covers:**
- **Data Preparation**: Downloading and processing historical S&P 500 stock price data using `yfinance`
- **Returns Calculation**: Computing various momentum-based returns (1-day, 5-day, etc.)
- **Technical Indicators**: Calculating Relative Strength Index (RSI) for each stock
- **Trading Strategy Development**: Building a simple RSI-based trading strategy (go long when RSI < 65)
- **Backtesting**: Evaluating strategy performance using cumulative returns, calendar returns, CAGR, and Sharpe ratio
- **Data Wrangling**: Proper handling of missing data and multi-index DataFrames

**Key Concepts:**
- Historical price data retrieval and cleaning
- Momentum indicators and technical analysis
- Strategy backtesting fundamentals
- Performance metrics (CAGR, Sharpe ratio)

---

### Lesson 2: Unsupervised Learning
**Files:** 
- `l2-unsupervised-learning_Exercise1.ipynb`
- `l2-unsupervised-learning_Exercise2.ipynb`

**Exercise 1 - K-Means Clustering:**
- **Stock Clustering**: Grouping stocks based on return characteristics (mean and standard deviation)
- **Feature Engineering**: Standardizing features using `StandardScaler`
- **Elbow Method**: Determining optimal number of clusters using inertia analysis
- **Visualization**: Plotting cluster characteristics to identify distinct stock groups

**Exercise 2 - Principal Component Analysis (PCA):**
- **Dimensionality Reduction**: Reducing high-dimensional return data (multiple momentum periods) to fewer principal components
- **Feature Selection**: Using PCA to identify the most important features for trading
- **Variance Explained**: Understanding how much information is retained in reduced dimensions
- **Data Preprocessing**: Handling multiple momentum periods (1, 2, 3, 29, 30, 31, 59, 60, 61 days)

**Key Concepts:**
- Unsupervised learning for pattern discovery
- Clustering algorithms (K-means)
- Dimensionality reduction techniques (PCA)
- Feature standardization and scaling

---

### Lesson 3: Supervised Learning - Regression Models
**Files:**
- `l3-supervised-learning-regression_Exercise1.ipynb`
- `l3-supervised-learning-regression_Exercise2.ipynb`

**Exercise 1 - Linear Regression:**
- **Predictive Modeling**: Using past returns to predict future returns
- **Feature Engineering**: Creating features from multiple momentum periods (1, 5, 15, 20 days)
- **Train/Test Split**: Time-series aware data splitting (70/30 split)
- **Model Training**: Building linear regression models using `sklearn` and `statsmodels`
- **Model Evaluation**: Assessing prediction accuracy and model performance

**Exercise 2 - Elastic Net Regression:**
- **Regularization**: Combining L1 (Lasso) and L2 (Ridge) regularization
- **Feature Selection**: Using Elastic Net to automatically select relevant features
- **Hyperparameter Tuning**: Optimizing alpha and l1_ratio parameters
- **Overfitting Prevention**: Regularization techniques to improve generalization

**Key Concepts:**
- Supervised learning for return prediction
- Linear regression models
- Regularization techniques (Elastic Net)
- Time-series cross-validation
- Feature importance analysis

---

### Lesson 4: Supervised Learning - Classification Models
**Files:**
- `l4-supervised-learning-classification_Exercise1.ipynb`
- `l4-supervised-learning-classification_Exercise2.ipynb`

**Exercise 1 - Classification Basics:**
- **Binary Classification**: Converting continuous returns to binary outcomes (positive/negative)
- **Target Variable Creation**: Creating indicator variables for positive returns
- **Classification Models**: Building models to predict whether returns will be positive or negative
- **Model Evaluation**: Using accuracy, precision, and recall metrics
- **Feature Engineering**: Using momentum indicators as features for classification

**Exercise 2 - Decision Tree Classifiers:**
- **Tree-Based Models**: Using decision trees for classification
- **Non-Linear Patterns**: Capturing complex relationships between features and outcomes
- **Feature Importance**: Understanding which features drive classification decisions
- **Model Interpretability**: Visualizing decision tree structures

**Key Concepts:**
- Binary classification in trading
- Decision tree algorithms
- Classification metrics (accuracy, precision, recall)
- Feature importance in classification models

---

### Lesson 5: Reinforcement Learning
**File:** `l5-reinforcement-learning_Exercise1.ipynb`

**What it covers:**
- **Custom Trading Environment**: Creating a Gymnasium-compatible environment for trading
- **State Space Design**: Defining observations (returns) and actions (buy/hold)
- **Reward Function**: Designing rewards based on trading decisions
- **Q-Learning Agent**: Implementing a Q-learning algorithm for trading decisions
- **Policy Learning**: Training an agent to learn optimal trading strategies through trial and error
- **Exploration vs Exploitation**: Balancing exploration (epsilon-greedy) with exploitation

**Key Concepts:**
- Reinforcement learning fundamentals
- Custom Gymnasium environments
- Q-learning algorithm
- Reward function design
- Policy optimization

---

## Common Utilities

All exercises use shared utility functions from `shared.func_lib`:

- `create_hist_prices()`: Downloads S&P 500 historical price data
- `compute_returns()`: Calculates momentum-based returns
- `compute_BM_Perf()`: Computes benchmark performance metrics
- `compute_strat_perf()`: Evaluates strategy performance
- `calculate_rsi()`: Calculates Relative Strength Index
- `find_elbow_point()`: Identifies optimal cluster count
- `plot_optimal_cluster_point()`: Visualizes clustering results

## Data

All exercises work with:
- **S&P 500 stocks**: Historical price data from Yahoo Finance
- **Time Period**: Default 2000-2024 (configurable)
- **Returns**: Multiple momentum periods (1-day, 5-day, 15-day, 20-day, etc.)
- **Features**: Various technical indicators and momentum metrics

## Prerequisites

- Python 3.10+
- Jupyter Notebook
- Required packages (see `pyproject.toml`):
  - pandas, numpy, matplotlib
  - scikit-learn, statsmodels
  - yfinance, requests
  - gymnasium (for reinforcement learning)

## Usage

1. Ensure all dependencies are installed: `uv sync`
2. Start Jupyter: `jupyter notebook`
3. Open the desired exercise notebook
4. Follow the instructions in each cell to complete the exercises

## Learning Path

The lessons are designed to be completed sequentially:
1. **Lesson 1**: Foundation - data preparation and basic strategies
2. **Lesson 2**: Unsupervised learning - discover patterns without labels
3. **Lesson 3**: Supervised regression - predict continuous returns
4. **Lesson 4**: Supervised classification - predict direction (up/down)
5. **Lesson 5**: Reinforcement learning - learn optimal strategies through interaction

Each lesson builds upon concepts from previous lessons, creating a comprehensive understanding of AI applications in quantitative trading.

