import pymysql
conn=pymysql.connect(
    host='localhost',
    user='root',
    password='Ps@171817',
    database='database1'
)
cur=conn.cursor()
#sql="create table employee1(id int primary key,name varchar(20),salary int)"
#sql="insert into employee1 values(1,'alice',50000)"
#sql="insert into employee1 values(2,'paru',60000)"
#sql="insert into employee1 values(3,'malu',70000)"
#sql="insert into employee1 values(4,'anu',80000)"
# sql="insert into employee1 values(5,'ammu',90000)"
sql="select * from employee1"

cur.execute(sql)
#row=cur.fetchall()#dta in the form of nested tuple with each tuple representing row
#print(row)
# #for i in row:
#     print(i[0],i[1],i[2])
conn.commit()
conn.close()
#row=cur.fetchone()
row=cur.fetchmany(2) #data in the form of nested tuple with no of rows specified
