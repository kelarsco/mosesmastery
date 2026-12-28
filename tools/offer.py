"""One time CRO audit offer. Every generated page reads the wording from here.
To change the price or the credit: edit the lines below, run python3 tools/build_blog.py,
then update the audit line in llms.txt and in supabase/functions/chat/index.ts (and redeploy that function)."""
AUDIT_LINE = "One time deep CRO audit: $250, fixed price."
CREDIT = "The full $250 is credited toward any project you start with us within 14 days of receiving your audit."
AUDIT_LINE_DE = "Einmaliger, ausführlicher CRO-Audit: 250 US-Dollar Festpreis."
CREDIT_DE = "Die vollen 250 US-Dollar rechnen wir auf jedes Projekt an, das Sie innerhalb von 14 Tagen nach Erhalt des Audits mit uns starten."
