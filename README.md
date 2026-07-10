# Black-Scholes / Monte Carlo Options Pricing

Black-Scholes closed-form pricing and Greeks for European options, validated against finite difference and Monte Carlo methods.

## Features

Black-Scholes closed-form pricing for European calls and puts. All five Greeks (Delta, Gamma, Theta, Vega, Rho) via closed-form formulas. Finite difference (bump and reprice) validation for Delta and Gamma. Monte Carlo simulation with convergence analysis. Six visualizations: option price vs stock price, delta vs stock price, gamma vs stock price across multiple expiries, vega vs stock price across multiple expiries, theta vs time to expiration, Monte Carlo convergence vs Black-Scholes. Four pytest tests: put-call parity, delta identity, gamma call/put equality, finite difference vs closed-form agreement.

## Project Structure

- `src/black_scholes.py` — closed-form price and Greeks for European calls and puts.
- `src/finite_difference.py` — bump-and-reprice Delta and Gamma for numerical validation.
- `src/monte_carlo.py` — Monte Carlo simulation and convergence analysis against Black-Scholes.
- `src/visualizations.py` — the six plots listed above.
- `tests/test_pricing.py` — parity, identity, and cross-method agreement tests.
- `notebooks/demo.ipynb` — end-to-end walkthrough of pricing, Greeks, and plots.

## How to Run

```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pytest tests/test_pricing.py
```

Then open `notebooks/demo.ipynb`.

## Assumptions

Black-Scholes rests on a fixed set of assumptions. Each one fails in a specific, predictable way in real markets.

**Lognormal returns.** The model assumes stock prices follow geometric Brownian motion, so log returns are normally distributed. Real return distributions have fatter tails and negative skew, especially in equities. Extreme moves happen more often than the model predicts, which is why out-of-the-money puts trade at higher implied volatility than the model would assign them.

**Constant volatility.** Black-Scholes takes one volatility input for the life of the option. In practice, implied volatility varies by strike and by expiry, producing the volatility smile or skew. A single flat vol cannot reproduce that surface, so the model systematically misprices options away from the money: it overprices near-the-money options relative to wings in some regimes and underprices tail risk in others. Traders quote different vols per strike precisely to patch this hole, which means the "Black-Scholes price" for a given option is really Black-Scholes plus a market-supplied correction.

**No jumps.** The model assumes continuous price paths with no discontinuous jumps. Earnings announcements, macro releases, and liquidity shocks produce gap moves that Black-Scholes cannot generate. Jump risk is priced into short-dated, event-driven options as extra implied volatility, which the model has no mechanism to represent directly.

**Continuous hedging and gamma exposure.** Black-Scholes assumes a delta-hedged position can be rebalanced continuously at zero cost, which makes the hedge risk-free. Real hedging happens in discrete time. Between rebalances, gamma exposure means the hedge error grows with the size of the price move, and that error is uncompensated by the model's assumptions. This is the direct reason realized hedging P&L is noisy even when the model's inputs are correct on average.

**Constant risk-free rate.** The model treats the risk-free rate as fixed over the option's life. Rates move, and for long-dated options the discounting and forward price both depend on a rate path the model ignores. This mostly matters for LEAPS and long-dated FX or rates-linked options, less so for short-dated equity options.

**No transaction costs.** The model assumes hedging is frictionless: no bid-ask spread, no commissions, no market impact. Every real rebalance pays the spread. For high-gamma, short-dated options, the rebalancing frequency needed to track the theoretical hedge makes transaction costs a material drag that the model does not account for at all.

## Method Comparison

Black-Scholes and Monte Carlo price the same model under identical assumptions: lognormal returns, constant volatility, constant rate. Monte Carlo simulates the terminal distribution directly and averages discounted payoffs, so as the number of paths N grows, the Monte Carlo price converges to the closed-form Black-Scholes price. The error decreases at a rate of 1/sqrt(N), so quadrupling N halves the error. This is a check on simulation correctness, not a test of the model's real-world validity, since both methods share the same assumptions.

Finite difference Greeks are computed by bumping an input (spot for Delta and Gamma) and repricing with the closed-form formula, then taking a numerical derivative. This validates that the closed-form Greek formulas are implemented correctly. With a small enough bump size, finite difference Delta and Gamma should agree with the closed-form values to several decimal places. Disagreement points to a bug in either the closed-form derivative or the bump implementation, not a modeling issue.
