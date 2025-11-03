

alist =[10,20,30]
alist[0] = 100
print(alist)


atup = (10,20,30)
#atup[0] = 100
print(atup)


atup = (10,20,30)
alist = list(atup) # typecasting:converting from one object to another object
alist[0] = 100     # making changes
atup = tuple(alist) # reconverting back to tuple
print(atup)

#list of lists
empdb = [["ram","singh",'1-1-90'],['rita','singh','2-2-95']]

# list of tuples
empdb = [("ram","singh",'1-1-90'),('rita','singh','2-2-95')]

