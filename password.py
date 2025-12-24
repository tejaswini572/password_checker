password=input("Enter your password")
score=0
for ch in password:
    if ch.isdigit():
        score+=1
        break

for ch in password:
    if ch.isupper():
        score+=1
        break

for ch in password:
    if ch.islower():
        score+=1
        break

special="!@#$%^&890-="
for ch in password:
    if ch in special:
        score+=1
        break

if score<=2:
    print("Weak Password")
elif score>2 and score<4:
    print("Medium password")
else:
    print("Strong password")
        