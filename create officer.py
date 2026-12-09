
import auth

auth.create_auth_tables()

officer_id = auth.add_officer(
    "Government Officer",
    "officer01",
    "Officer@123",
    "Water Supply Department"
)

if officer_id:
    print("Officer Created Successfully!")
    print(f"Officer ID: TN-OFF-{officer_id:05d}")
else:
    print("Officer Username Already Exists!")
