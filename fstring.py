letter = "hey my name is {0} and i am from {1}"
country = "pakistan"
name = "harry"

print(letter.format(country,name))
print(f"hey my name is {{name}} and i am from {country}")
price=49.21
txt=f"for only {price:.2f} dolars"
#print(txt.format(price=50.312476))
print(txt)
print(type(f"(2*30)"))