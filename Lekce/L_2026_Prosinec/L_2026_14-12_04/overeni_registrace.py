jmeno = input("Zadejte své jméno:").strip()
email = input("Zadej svůj e-mail:").strip()
heslo = input("Zadej své heslo:").strip()

if not jmeno:
    print("\n Neplatná registrace: Jmeno nesmí být prázdné.")
elif " " in jmeno:
    print("\n Neplatná registrace: Jméno nesmí obsahovat mezery.")
elif "@" not in email or "." not in email:
    print("\n Neplatná registrace: E-mail musí obsahovat @ a .")

print("Code in progress...")