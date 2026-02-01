print('Trade Risk Validator Initialized')
total_capital = 10000
left = total_capital
risk_per_trade_percentage = 1
list_of_trades_and_risks = [1.3,2,2.1,0.5,0.8,1.5,1.1,2.5,0.9,1.0,1.2,0.7,1.4,2.2,1.6]
for risk in list_of_trades_and_risks:
    if risk > risk_per_trade_percentage:
        risk_on_this_trade = (risk/100) * left
        left -= risk_on_this_trade
        print(f"You are taking too much risk on this trade is: {risk_on_this_trade:.2f}. Your current capital after this trade would be: ${left:.2f}")
    else:
        risk_on_this_trade = (risk/100) * left
        left -= risk_on_this_trade
        print(f"Your risk on this trade is: {risk_on_this_trade:.2f}. Your current capital after this trade would be: ${left:.2f}")
