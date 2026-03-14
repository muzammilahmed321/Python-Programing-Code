dic={
"harry": "human being",
"spoon": "object",
 234:"muzamil",
 112:"shazeeb",
 224:"tafseer"
}
info={"name":"muzamil","age":19,"eligible":True}
print(dic["harry"])
print(dic["spoon"])
print(dic[234])
print(dic[112])
print(dic[224])
print(info)
print(info.get("name"))
print(info["age"])
#print(info.keys())
#for keys in info.keys():
  #print(f"the value corespond to the key {keys} is {info[keys]}")
#print(info.items())
for key, value in info.items():
  print(f"the value corespond to the key {key} is {value}")