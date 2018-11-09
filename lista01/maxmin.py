def result(maximo,minimo):
	return "Maximo = %s\nMinimo = %s\n" % (maximo, minimo)

def maxmin1(v):
	maximo = v[0]
	minimo = v[0]
	for i in range(1,len(v)):
		if v[i] > maximo:
			maximo = v[i]
		elif v[i] < minimo:
			minimo = v[i]
	return "MaxMin1\n" + result(maximo,minimo)

def maxmin2(v):
	maximo = v[0]
	minimo = v[0]
	for i in range(1,len(v)):
		if v[i] > maximo:
			maximo = v[i]
		if v[i] < minimo:
			minimo = v[i]
	return "MaxMin2\n" + result(maximo,minimo)

def maxmin3(v):
	n = len(v)
	if n == 0:
		return []
	if (n % 2) > 0:
		v.append(v[n-1])
		fimDoAnel = n - 1
	else:
		fimDoAnel = n - 2
	if v[0] > v[1]:
		maximo = v[0]
		minimo = v[1]
	else:
		maximo = v[1]
		minimo = v[0]
	total_comp = 1
	i = 2
	while i <= fimDoAnel:
		total_comp += 1
		if v[i] > v[i+1]:
			if v[i] > maximo:
				maximo = v[i]
			if v[i+1] < minimo:
				minimo = v[i+1]
		else:
			if v[i] < minimo:
				minimo = v[i]
			if v[i+1] > maximo:
				maximo = v[i+1]
		total_comp += 2
		i += 2
	return "MaxMin3\n" + result(maximo,minimo)

vetor = [2, 5, 9, 3, 1, 10]
print(maxmin1(vetor))
print(maxmin2(vetor))
print(maxmin3(vetor))