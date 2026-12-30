from database import initialize_database, add_task, get_tasks



def main():

	initialize_database()
		
	add_task(
	"Learn SQL",
	"Practice INSERT and SELECT",
	"High"
)

	print("Task added successfully!")

tasks = get_tasks()
print(tasks)	


if __name__== "__main__":
	main()
