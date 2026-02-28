from zipfile import ZipFile
# Load passwords into a list
with open("Ashley-Madison.txt", "r", encoding="latin-1") as f:
    passwords = [line.strip() for line in f]

print("Total passwords loaded:", len(passwords))


for i, password in enumerate(passwords):

    # Print progress every 10,000 attempts
    if i % 10000 == 0:
        print("Trying password #", i, ":", password)

    try:
        with ZipFile("whitehouse_secrets.zip") as zf:
            zf.extractall(pwd=password.encode("ascii"))

        print("\nPASSWORD FOUND:", password)
        break

    except:
        continue