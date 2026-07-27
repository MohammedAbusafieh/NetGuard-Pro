from risk_check import check_risk


ports = [80,443,445]


risk, reason = check_risk(ports)


print("Risk:", risk)
print("Reason:", reason)