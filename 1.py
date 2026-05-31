with open("sample.txt","r") as f:
    data = f.read()
if "python" in data:
    print("exist")
else:
    print("not exist")