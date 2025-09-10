#  Read a file but all the content is in uppercase
with open("Sample_doc.txt", encoding="utf-8") as fp:
    data = fp.read()
    print(data.upper())