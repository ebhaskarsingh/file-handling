
# find the longest word in a file//
with open("sample.txt","r") as f:
    data = f.read()
longest = ""
for i in data.split():
    if len(i) > len(longest):
        longest = i
print("the longest word in the file is :",longest)
