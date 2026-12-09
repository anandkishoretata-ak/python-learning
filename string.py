#replace()
# phoneno="+91(456)890-1234"
# print(phoneno.replace("+", "00").replace("(","").replace(")","").replace("-","")) 

#strip()
# text="  python is a High level programming Language   "#.strip()
#print(text)
# print(len(text))
# print(len(text.strip()))
# print(len(text)-len(text.strip()))
# no_of_spaces=len(text)-len(text.strip())
# data_cleaned=len(text)==len(text.strip())
# print("no of space in the text is", no_of_spaces)
# print("data is cleaned:", data_cleaned)

#lower() and upper()
# print(text.upper())
# print(text.lower())

#small task
# a="968-anand, (d@d@ engineer);; 27y   "
# print(a.replace("968-","Name:").replace(","," |")
#       .replace("(","role :")
#       .replace("d@d@","data")
#       .replace(")"," | ")
#       .replace(";;","age :")
#       .replace("y","years"))

# print(a.replace("968-anand","kishore"))




#searching

# date="2023-06-20 "
# print(date.startswith("2023"))
# print(date.endswith("30"))
# print(date.find("06"))

# phone1="+91-970-4267321"
# phone2="91-970-4267321"
# phone3="970-4267321"
# print(phone1.startswith("+91"))
# print(phone2[phone1.find("-"):])
# print(phone3[phone3.find("9"):])

#validation
# country="uk"
# print(country.isalpha())

# phone="906579439797"
# print(phone.isalpha())
# print(phone.isnumeric())


