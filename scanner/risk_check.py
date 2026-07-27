def check_risk(ports):

    dangerous_ports = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        445: "SMB",
        3389: "RDP"
    }

    found = []

    for port in ports:
        if port in dangerous_ports:
            found.append(
                f"{port} ({dangerous_ports[port]})"
            )


    if len(found) >= 2:
        return "HIGH", ", ".join(found)

    elif len(found) == 1:
        return "MEDIUM", ", ".join(found)

    else:
        return "LOW", "No dangerous ports detected"