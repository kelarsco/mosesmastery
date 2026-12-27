"""One time CRO audit offer. Every generated page reads the wording from here.
The launch price is limited to the first 3 stores. When 3 stores have bought it:
  1. set LAUNCH_ON = False and run python3 tools/build_blog.py
  2. delete the "launch price" line in llms.txt and in supabase/functions/chat/index.ts, then redeploy that function."""
LAUNCH_ON = True

PRICE = "from $1,000"
LAUNCH = " Launch price: $500 for the first 3 stores." if LAUNCH_ON else ""
LAUNCH_DE = " Einführungspreis: 500 US-Dollar für die ersten 3 Shops." if LAUNCH_ON else ""
AUDIT_LINE = f"One time CRO audit {PRICE}.{LAUNCH}"
CREDIT = "If you join a monthly growth plan within 30 days of receiving your audit, what you paid for the audit comes off your first month."
AUDIT_LINE_DE = f"Einmaliger CRO-Audit ab 1.000 US-Dollar.{LAUNCH_DE}"
CREDIT_DE = "Wenn Sie innerhalb von 30 Tagen nach Erhalt des Audits einen monatlichen Growth-Marketing-Plan starten, rechnen wir den bezahlten Audit-Preis auf den ersten Monat an."
