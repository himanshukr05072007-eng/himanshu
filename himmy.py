student = ["himanshu" , "aman", "alok" , "prince"]

marks = [
    [50 , 40 , 80],
    [70 , 90 , 60],
    [50 , 65 , 78],
    [60 , 85 , 95],
]

print("===================student marks card=====================")

for index,(name , score) in enumerate(zip(student , marks),start=1):
    total = sum(score) 
    percentage =total/len(score)
    status = "pass" if percentage >=40 else "fail"

    print("\nstudent no",index)
    print("name",name)
    print("marks",score)
    print("total",total)
    print("percentage",percentage)
    print("status",status)

    print("himanshu")

    print("hello git hub updated succesfully")