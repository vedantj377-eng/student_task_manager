import mysql.connector

# Database Connmection Details
def get_database_connection():

    connection = mysql.connector.connect(

    host ="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
    user= "3YuUNP7y9HvNCUz.root",
    password = "G5aN7zbPlMLqpHz1",
    database = "student_task_manager",
    port="4000"

    )

    return connection
