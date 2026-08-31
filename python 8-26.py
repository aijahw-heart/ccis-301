print("welcome to cis301\n")

num_list = [1,2,3,5,7,0]
for x in num_list:
    print(x)

num_list = list()
num_list.append('x')
#print(num_list)
# num_list[2] = "C"
#print(num_list[0])

num_list.sort()
print(num_list)
print(num_list.reverse())
print(num_list)
student = {'name': 'Bob', 'grades': [90,89,88,95]}

print(student["name"])
for k in student.keys():
    print(k+" : "+str(student[k]))