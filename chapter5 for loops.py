#For loops - for loops are used for sequential traversal of a sequence (list, tuple, string)
#for loop syntax
#for element in list:
# some work
#bystring
str = "snam's wrld"
for char in str:
    if(char == 'o'):
        print("o found")
else:
    print("not found")

#by list
num = [1,2,4,5,6,7]
for val in  num:
    print(val)

#by tuple
tup = (1,2,4,5,5,4)
for val in tup:
     print(val)

#practice quesiton 1,2

list = (1,4,9,16,25,36,49,64,81,100,49)
x = 49
idx = 0
for num in list:
    if(num == x):
        print("numbr found at index",idx)
        break
        idx += 1

        #chapter-5 Loops
#Loops are used to repeat instructions in python 
 
#While loop 
#count - iterator
#1st iteration means rotation of the loop for the first time
count = 1
while(count <=5):
    print("Hello")
    count = count + 1
print(count)

i = 1
while(i <= 5):
    print("Shaikhanam",i)
    i += 1
print(i)

#print number 1 to 5
i = 5 
while(i >= 1):
    print(i)
    i -= 1
print("loop ended")

#Let's practice 
#practice question1
i = 1
while(i <= 100):
    print(i)
    i += 1

print("loop ended")

#practice question2 
i = 100
while(i >= 1): # stopping condition
    print(i)
    i -= 1

print("loop ended")

#practice question3 
n = int(input("enter a number:"))
i = 1 
while(i <= 10):
    print(n*i) # print the table of n
    i += 1
    
#practice question4
nums = [1,4,9,16,25,36,49,64,81,100]
heroes = ["ironman","thor","superman","batman"]
 #traversing a list  using while loop
idx = 0 
while(idx < len(heroes)):
    print(heroes[idx]) #nums of [0]
    idx += 1


#practice question5
nums = (1,4,9,16,25,36,49,64,81,100)
i = 1
x = 36
while(i < len(nums)):
    if nums[i] == x:
        print("found at index",i)
        break
    else:
        print("finding...")
    i += 1

#Break $ Continue
#break is use to exit the loop when a certain condition is met

e = 1 
while(e <= 5):
    print(e)
    if(e == 3):
        e += 1

#continue is used to skip the current iteration and move to the next iteration
f = 1
while(f <= 1):
    if(f == 3):
        f+=1
        continue
    print(f)
    f+=1

    



