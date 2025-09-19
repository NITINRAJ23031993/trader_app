def calc_lot(balance, risk_pct, stop_loss_ticks, pip_value=0.1):
    risk_amount = balance * (risk_pct/100.0)
    if stop_loss_ticks * pip_value == 0:
        return 0.01
    lot = risk_amount / (stop_loss_ticks * pip_value)
    return max(0.01, round(lot, 2))

def check_drawdown(peak, current, max_dd_pct):
    dd = (peak - current) / peak * 100.0
    return dd >= max_dd_pct
