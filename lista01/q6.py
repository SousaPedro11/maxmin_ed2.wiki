#f = open('q6result.txt','w')
for n in range(-50,50):
	result = "%s %s %s\n" % (n, n**5, 2**n)
	if n==1:
		print(result)
#		f.write(result)
	elif n**5 > 2**n:
		print(result)
#		f.write(result)
	elif n==23:
		print(result)
#		f.write(result)
#f.close