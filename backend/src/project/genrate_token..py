from nordigen import NordigenClient
import time


# Step 1: Create client with secret credentials
client = NordigenClient(
    secret_id="id",
    secret_key="key"
)

client.generate_token()
# 2. Find Revolut institution
institution_id = client.institution.get_institution_id_by_name("GR", "Revolut")
print("✅ Found Revolut institution:", institution_id)

# 3. Create agreement
agreement = client.agreement.create_agreement(
    institution_id=institution_id,
    max_historical_days=90,
    access_valid_for_days=30,
    access_scope=["balances", "details", "transactions"]
)
print("✅ Created agreement:", agreement["id"])

# 4. Create requisition (use dummy redirect)
requisition = client.requisition.create_requisition(
    redirect_uri="https://localhost/done",
    institution_id=institution_id,
    agreement=agreement["id"],
    reference_id="dev-user-001",
    user_language="EN"
)
print("🔗 Please open this URL in your browser and log into Revolut:")
print(requisition["link"])

# 5. Wait for user to authorize
input("\n🚀 After completing login, press Enter to continue...")

# 6. Check status
status = client.requisition.get_requisition_by_id(requisition["id"])
print("📡 Requisition status:", status["status"])

# 7. If linked, get accounts
if status["status"] == "LN":
    account_ids = client.requisition.get_account_ids(requisition["id"])
    print("✅ Linked account IDs:", account_ids)
else:
    print("❌ Not linked yet. Try again later or check the requisition link.")

