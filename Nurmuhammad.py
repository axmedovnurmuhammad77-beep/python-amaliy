print("FOR siklida continue va break")

for number in range(1, 8):
	if number == 3:
		continue
	if number == 6:
		break
	print(number)

print("While siklida continue va break")

number = 0
while number < 7:
	number += 1
	if number == 3:
		continue
	if number == 6:
		break
	print(number)
