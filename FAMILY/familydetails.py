
class Yadari:
    def __init__(self,name,age,village,work):
        self.name=name
        self.age=age
        self.village=village
        self.work=work 
    def show(self):
        print("Name",self.name)
        print("age",self.age)
        print("village",self.village)
        print("work",self.work) 
        print("--------------------")
familyList=[]        
while True:
    print("\n1. Family Details")
    print("2. display Family") 
    print("3. exit") 
    choice=int(input("Enter the number: ")) 
    if choice==1:
        name=input("Enter the name: ")
        age=input("Enter the age: ")
        village=input("Enter the village: ")
        work=input("Enter the work: ")
        s=Yadari(name,age,village,work) 
        familyList.append(s) 
        print("Add sucessfully family Details")
    elif choice==2:
        if not Yadari:
            print("family is not found")
        else:
            for i in familyList:
                i.show()
    elif choice==3:
        print("the program is Exist")
    else:
        print("synatx invalid")
            
        
s1=Yadari()
s1.show()