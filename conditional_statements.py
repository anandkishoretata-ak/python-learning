# marks=45
# if marks >=90:
#     print("A grade")
# elif marks >= 80:
#     print("B grade")
# elif marks >=70:
#     print("c grade")
# elif marks >= 50:
#     print("pass")
# else:
#     print("fail")


# marks=100
# assignment=False
# if assignment and marks >= 90:    
#     print("+A")
# elif marks >=90:
#     print("A grade")
# elif marks >= 80:
#      print("B grade")
# elif marks >=70:
#      print("c grade")
# elif marks >= 50:
#      print("pass")
# else:
#     print("fail")

# task
email="anand123@gmail.com"
# clean the string
email=email.strip()
# email must not a empty
if email == "":
    print("email cannot be a empty")
#email must contain a'.' and '@'
elif not('.' in email and '@' in email) :
    print("email must contain . and @")
# email must contain exactly one '@' symbol 
elif email.count('@')!=1:
    print("email must contain exactly one @.")
# email must end with '.com','.org', or '.net'
elif not email.endswith(('.com','.org','.net')):
    print("email must end with .com,.org,.net")
# email character 254
elif len(email)>254:
    print("email must not be longer than 254 characters")
# email must start and end with a letter or digit
elif not( email[0].isalnum()and email[-1].isalnum()):
    print("email must start and end with a letter or digit ")
else:
    print("email is valid.")            