import csv
print("=== OPERATION HYDRA FORENSIC REPORT ===")
print("Investigator: Somya Sharma | Roll No: 2301730129")
print("\n[1] EMAIL SPOOFING INDICATORS:")
print(open("evidence/phishing_email_sample.eml").read())
print("[2] CRITICAL BREACH LOGS:")
[print(l.strip()) for l in open("evidence/auth_access_logs.log") if "ALERT" in l or "CRITICAL" in l]
total = sum(int(r["amount_inr"]) for r in csv.DictReader(open("evidence/transaction_and_browser_trace.csv")))
print(f"\n[3] TOTAL FRAUDULENT AMOUNT TRACED: INR {total:,}")
