# read a file and print its contend//
with open("sample.txt","r") as f:
    data = f.read()
    print(data)



# read a file and count the number of character in it//
with open("sample.txt","r") as f:
    data = f.read()

print("the total number of character are:",len(data))





# read a file and count the number of words in it//
count = 0
with open("sample.txt","r") as f:
    data = f.read()

for i in data.split():
    count+=1
print("the total number of words are:",count)



# read a file and count the total number of lines in a file//
with open("sample.txt","r") as f:
    data = f.readlines()
print("the total number of lines are:",len(data))



# add a new line to an existing file using the append mode//
with open("sample.txt","a") as f:
    f.write("\nthis is a new line added to the file")


# copy the data from one file to another//
with open("sample.txt","r") as f:
    data = f.read()
with open("destination.txt","w") as f1:
    f1.write(data)

print("data copied successfully")

# check the word python exist in the file or not/
with open("sample.txt","r") as f:
    data = f.read()
if "python" in data.split():
    print("the word exist in the file")
else:
    print("the word does not exist in the file")

# count the numbe of times python occurs in the file//
with open("sample.txt","r") as f:
    data = f.read()
print("the word python occurs",data.split().count("python"),"times in the file")

# read a file and create a new file with the same content but in uppercase//
with open("sample.txt","r") as f:
    data = f.read()
data1 = data.upper()
with open("output.txt","x+") as f1:
    f1.write(data1)
