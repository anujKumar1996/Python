class MultiplFunctions():
    def triangle():
        Height=int(input("Height="))
        Breath=int(input("Breath="))
        Areaformula=(Height*Breath)/2
        print("Area formula=(Height*Breath)/2")
        print("Area of Triangle",Areaformula)
        Height1=int(input("Height1="))
        Height2=int(input("Height2="))
        Breadth=int(input("Breadth="))
        perimeteroftriangle=Height1+Height2+Breadth
        print("perimeter of Triangle",perimeteroftriangle)
        
    def triangle():
        Height=int(input("Height="))
        Breath=int(input("Breath="))
        Areaformula=(Height*Breath)/2
        print("Area formula=(Height*Breath)/2")
        print("Area of Triangle",Areaformula)
        
    def percentage():
        Sub1=int(input("Subject1="))
        Sub2=int(input("Subject2="))
        Sub3=int(input("Subject3="))
        Sub4=int(input("Subject4="))
        Sub5=int(input("Subject5="))
        Total=Sub1+Sub2+Sub3+Sub4+Sub5
        print("Total=",Total)
        Percentage=(Total/5)*100
        print("Percentage=",Percentage)
        
    def Eligible():
        Gender=str(input("Your Gender"))
        Age=int(input("Your Age"))
        if Gender=="male" and Age>21:
            print("You are Eligible")   
        elif Gender=="Female" and Age>18:
            print("You are Eligible") 
        else:
            print("You are not eligible")
            
    def oddEven():
        sum=int(input("Enter a number"))
        if sum%2==0:
            print("The given number is even")
        if sum%2==1:
            print("The given number is odd")
            
    def Subfields():
        AI=("Machine Learning, Neural Networks, Vision, Robotics, Speech Recogonisation, Natural Language Processing")
        print("Sub-fields in AI are")
        return AI 
 