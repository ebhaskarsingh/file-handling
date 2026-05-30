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
