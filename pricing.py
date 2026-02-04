from yield_curve import YieldCurve, market_data
face_value = 1000
coupon_rate = 0.05
maturity = 10
curve = YieldCurve(market_data)

def calculate_bond_price(face_value, coupon_rate, maturity, curve, payments_per_year):
    total_pv = 0
    total_periods = maturity * payments_per_year
    
    for period in range(1, total_periods + 1):
        years = period / payments_per_year
        rate_for_period = curve.get_rate(years) / 100
        cash_flow = (face_value * coupon_rate) / payments_per_year
        if period == total_periods:
            cash_flow += face_value
            
        pv_of_payment = cash_flow / (1 + rate_for_period)**years
        total_pv += pv_of_payment
    return total_pv

price_semi = calculate_bond_price(face_value, coupon_rate, maturity, curve, payments_per_year=2)
print(f"Semi-annual bond price: ${price_semi: .2f}")

price_annual = calculate_bond_price(face_value, coupon_rate, maturity, curve, payments_per_year=1)
print(f"Annual bond price: ${price_annual: .2f}")


def calculate_accured_interest(face_value, coupon_rate, payments_per_year, days_since_last_coupon):
    coupon_payment = (face_value * coupon_rate) / payments_per_year
    days_in_coupon_period = 360 / payments_per_year
    accrued_interest = (days_since_last_coupon / days_in_coupon_period) * coupon_payment
    return accrued_interest
accrued_interest = calculate_accured_interest(face_value, coupon_rate, payments_per_year=2, days_since_last_coupon=90)
print(f"Accrued Interest: ${accrued_interest: .2f}")
