RISK_QUESTIONS = [
    {"id":"passwords","area":"Password security","question":"How are employee passwords managed?",
     "options":["Unique strong passwords and password manager","Mostly strong passwords","Some shared or weak passwords","Frequent weak/shared passwords"]},
    {"id":"mfa","area":"Multi-factor authentication","question":"Is MFA enabled for email and important business accounts?",
     "options":["Enabled everywhere important","Enabled on some accounts","Planned but not enabled","Not enabled"]},
    {"id":"backups","area":"Data backups","question":"How often are important business files backed up and tested?",
     "options":["Automatic backups, tested regularly","Backups exist but testing is occasional","Manual or irregular backups","No reliable backups"]},
    {"id":"endpoint","area":"Endpoint protection","question":"How are computers protected against malware?",
     "options":["Updated endpoint protection on all devices","Protection on most devices","Basic or outdated protection","No consistent protection"]},
    {"id":"patching","area":"Updates and patching","question":"How quickly are operating systems and applications updated?",
     "options":["Updates applied promptly and monitored","Usually updated monthly","Updates are often delayed","Updates are rarely applied"]},
    {"id":"training","area":"Employee awareness","question":"How often do employees receive cybersecurity awareness training?",
     "options":["At least annually with phishing guidance","Occasional awareness reminders","Only during onboarding","No training"]},
    {"id":"firewall","area":"Network security","question":"Is a firewall configured and maintained?",
     "options":["Configured, updated and reviewed","Configured but rarely reviewed","Basic router firewall only","No known firewall protection"]},
    {"id":"access","area":"Access control","question":"How is access to business data managed?",
     "options":["Role-based, least-privilege access reviewed","Access mostly limited by job role","Many users have broad access","Access is not regularly controlled"]},
]

# Each answer maps to an exposure score: 0 (strong) to 3 (weak).
def assess_answers(answers):
    details = []
    total_points = 0
    max_points = len(RISK_QUESTIONS) * 3
    for q in RISK_QUESTIONS:
        options = q["options"]
        selected = answers.get(q["id"], options[-1])
        points = options.index(selected)
        total_points += points
        details.append({"Risk area": q["area"], "Selected practice": selected,
                        "Risk points": points, "Maximum points": 3})
    score = round((total_points / max_points) * 100)
    if score <= 25:
        level = "Low"
    elif score <= 50:
        level = "Medium"
    elif score <= 75:
        level = "High"
    else:
        level = "Critical"
    return {"score": score, "level": level, "details": details}
