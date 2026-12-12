def insert_student(name:str,math:int,eng:int):
    if type(math) == int and type(eng) == int:
        total = math+eng
        print(f"student name is {name} and dis total mark is {total}" )
    else :
        print("wrong data type")


insert_student('julfikar',54,57)