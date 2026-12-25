from database import initialize_database, add_task



def main():

	initialize_database()
		
	add_task(
	"Learn SQL",
	"Practice INSERT and SELECT",
	"High"
)

	print("Task added successfully!")

	


if __name__== "__main__":
	main()
