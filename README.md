# Bond Pricing Engine

A Python tool for pricing fixed-income bonds using yield curve interpolation.

## Features

- **Bond Price Calculation**: Computes present value of future cash flows (coupons + principal)
- **Yield Curve Interpolation**: Linear interpolation between market data points for any maturity
- **Flexible Payment Frequencies**: Supports annual, semi-annual, or custom payment schedules
- **Accrued Interest Calculation**: Uses 30/360 day count convention

## Installation

Requires Python 3.x 

## Usage

```python
from yield_curve import YieldCurve, market_data
from pricing import calculate_bond_price, calculate_accured_interest

# Create yield curve from market data
curve = YieldCurve(market_data)

# Price a bond
price = calculate_bond_price(
    face_value=1000,
    coupon_rate=0.05,
    maturity=10,
    curve=curve,
    payments_per_year=2
)

# Calculate accrued interest
accrued = calculate_accured_interest(
    face_value=1000,
    coupon_rate=0.05,
    payments_per_year=2,
    days_since_last_coupon=90
)
```

## Project Structure

| File | Description |
|------|-------------|
| `pricing.py` | Bond pricing and accrued interest functions |
| `yield_curve.py` | Yield curve class with linear interpolation |

## Market Data

Default yield curve data (US Treasury-style rates):

| Maturity | Rate (%) |
|----------|----------|
| 3 months | 4.35 |
| 6 months | 4.32 |
| 1 year | 4.28 |
| 2 years | 4.15 |
| 5 years | 4.18 |
| 10 years | 4.42 |

## How It Works

1. **Yield Curve**: Stores market rates at key maturities and interpolates linearly for intermediate values
2. **Bond Pricing**: Discounts each coupon payment and the final principal using the appropriate spot rate from the curve
3. **Accrued Interest**: Calculates the pro-rata portion of the current coupon based on days elapsed
