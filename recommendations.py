def get_recommendations(details):
    advice = {
        "Password security": "Require unique long passwords, use a reputable password manager, and prohibit password sharing.",
        "Multi-factor authentication": "Enable MFA first for email, administrator accounts, remote access and financial services.",
        "Data backups": "Use automated, versioned backups; keep at least one protected/offline copy and test restoration.",
        "Endpoint protection": "Install supported endpoint protection on all devices and keep signatures and software updated.",
        "Updates and patching": "Enable automatic security updates where practical and track unsupported software.",
        "Employee awareness": "Provide short recurring training on phishing, suspicious links, attachments and reporting procedures.",
        "Network security": "Use a properly configured firewall, change default router credentials and separate guest Wi-Fi.",
        "Access control": "Apply least privilege, role-based access, prompt account removal and periodic access reviews."
    }
    result = []
    for row in details:
        if row["Risk points"] >= 2:
            priority = "Critical" if row["Risk points"] == 3 else "High"
            result.append({"area": row["Risk area"], "priority": priority,
                           "recommendation": advice[row["Risk area"]]})
    if not result:
        result.append({"area":"Continuous improvement","priority":"Medium",
                       "recommendation":"Maintain current controls, review access regularly, test backups and repeat this assessment periodically."})
    return result
