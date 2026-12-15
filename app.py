
def main():
	print("welcome to note app")
	notes = []

	while True:
		note = input("enter a note (leave empty to finish):")
		if note == "":
			break
		notes.append(note)
	

	if notes:
		print("you added the following notes:")
		for n in notes:
			print(f"- {n}")
	else:
		print("no notes were added")

if __name__ == "__main__":
	main()

