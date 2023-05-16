s = "  Hello, World!  "

print(s.strip())
print(s.strip().lower())
print(s.strip().replace(",", ""))
print("-".join(s.strip().split()))
print(s.strip().startswith("Hello"))
print("rld" in s)
