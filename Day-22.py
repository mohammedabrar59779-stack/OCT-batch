'''print('secure connection has been established to bank server')
try:
   p=int(input('enter your principal amount'))
   t=int(input('enter the duration '))
   r=10
   si=(p*t*r)/100
   print('simple interst=',si)
except:
   print('please enter valid number numerical')
print('secure connection has been closed to the bank server')'''






'''print("Exeution started normally")
lst=[10,20,0,40,50]
d={1: "c" ,2: "java" , 3: "python", 4: "c++"}
try:
    r=int(input("enter the tank of the languages:"))
    print(d[r])
    num=int(input("enter the index of numerator:"))
    den=int(input("enter the index of deominator:"))
    print(lst[num] / lst[den])
except KeyError:
    print("key does not exist")
except IndexError:
    print("index out of bounds")
except ZeroDivisionError:
    print("division by zero")
except:
    print("hey some issue occured")
print("exeution terminated normally")'''



def validate(mob):
        if len(mob) == 10:
            print("valid mobile number")
        else:
            raise ValueError
def main():
        mob = input()
        validate(mob)
main()