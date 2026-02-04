def interpolate(x0, y0, x1, y1, x):
    y = y0 + (x - x0) * (y1 - y0) / (x1 - x0)
    
    return y 

market_data = {
    0.25: 4.35,   
    0.5:  4.32,  
    1:    4.28,
    2:    4.15,
    5:    4.18,
    10:   4.42
}
class YieldCurve: 
    def __init__(self, market_data):
        self.data = market_data
        
    def get_rate(self, maturity):
        if maturity in self.data:
            return self.data[maturity]
        else:
            maturities = sorted(self.data.keys())
            for i in range(len(maturities) - 1):
                if maturities[i] < maturity < maturities[i+1]:
                    x0 = maturities[i]
                    x1 = maturities[i+1]
                    y0 = self.data[maturities[i]]
                    y1 = self.data[maturities[i+1]]
                    rate = interpolate(x0, y0, x1, y1, maturity)
                    return rate
            
            
            
        
    
curve = YieldCurve(market_data)

