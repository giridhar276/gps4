name = "python programming"
print(name)
print("I love",name)
#string[start:stop:step]
#string slicing
print(name[0])
print(name[1])
print(name[0:8])
print(name[0:17:2])
print(name[0:17:3])
print(name[::]) # from the beginning till the end
print(name[::-1])


name = "python programming"
print("total no.of characters :", len(name))
print(name.capitalize())
print(name.title())
print(name)  # string will remain same
print(name.split())
print(name.count("p"))
print(name.count("q"))
print(name.endswith("g"))
print(name.endswith("t"))
print(name.startswith("p"))
print(name.find("min")) # if substring found.. it returns index of the substring else -1
print(name.find("rt"))
print(name.isupper()) # just validating.. we are not displaying in upper
print(name.upper())
print(name.islower())
print(name.lower())
aname = " python  "
print(len(aname))
print(aname.strip())
print(len(aname.strip()))
print(len(aname.lstrip()))
print(len(aname.rstrip()))