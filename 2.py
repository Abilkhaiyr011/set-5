f = open("mailbox.txt")
count = 0

for line in f:
    count = count + 1

f.close()

out = open("output.txt", "w")
out.write(str(count))
out.close()