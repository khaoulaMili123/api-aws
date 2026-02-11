import mysql.connector 

connection = mysql.connector.connect( host="kh-mysql-1.c1w828ag46u3.eu-north-1.rds.amazonaws.com", 
                                     user="admin", 
                                     password="haroun2021", 
                                     database="cloud" ) 
cursor = connection.cursor() 
cursor.execute("SELECT * FROM presta") 
for row in cursor.fetchall(): 
    print(row) 
connection.close()