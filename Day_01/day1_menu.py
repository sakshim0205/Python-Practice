print("Day 1")
problem = int(input("choose the problem to solve \n 1. checking number even or odd. \n 2. checking largest of 3 numbers. \n 3. calculator \n 4. Prime Number Check \n 5. Factorial of Number \n 6. Fibonacci Series \n 7. Palindrome Number/String \n 8. Reverse a String \n 9. Sum of Digits \n 10. Count Vowels in String \n Enter problem number:"))

match problem:
        case 1:
                print("checking number even or odd.")
                x = int(input("Enter a number: "))

                if x == 0:
                        print(f"0 is neither even nor odd number.")
                elif x%2 == 0:
                        print(f"{x} is an even number.")
                else :
                        print(f"{x} is an odd number.")
                
        case 2:
                print("checking largest of 3 numbers.")

                num1= int(input("Enter 1st number: "))
                num2= int(input("Enter 2nd number: "))
                num3= int(input("Enter 3rd number: "))

                if num1 > num2 and num1 > num3:
                        print(f"{num1} is the largest number")
                elif num2 > num1 and num2 > num3:
                        print(f"{num2} is the largest number")
                else:
                        print(f"{num3} is the largest number")


        case 3:
                print("calculator")
                operation = int(input("choose the operation \n1. Addition \n2. Subtraction \n3. Multiplication \n4. Division\nEnter operation number:"))
                x= int(input("Enter 1st number: "))
                y= int(input("Enter 2nd number: "))
                match operation:
                        case 1:
                                result = x + y
                                print(f"Addition of {x} and {y} is {result}")
                        case 2:
                                result = x - y
                                print(f"substraction of {x} and {y} is {result}")
                        case 3:
                                result = x * y
                                print(f"multiplication of {x} and {y} is {result}")
                        case 4:
                                result = x / y
                                print(f"division of {x} and {y} is {result}")
                        case _:
                                print("Enter a valid operation number")


        case 4:
                print("checking number is prime")
                x = int(input("Enter a number: "))
                is_prime =True
                if x<=1:
                        print("prime numbers are always greater than 1")
                else:
                        for i in range(2,x):
                                if x % i ==0:
                                        is_prime = False
                                
                        if is_prime == True:
                                print(f"{x} is a Prime number.")
                        else:
                                print(f"{x} is not a prime number.")
                

        case 5:
                print("factorial of a number.")
                x= int(input("Enter a number: "))
                result= 1
                for i in range(1, x+1):
                        result = i*result
                        
                print(f"Factorial of {x} is {result}")


        case 6:
                print("fibonacci series")
                x= int(input("Enter a number of terms you want: "))
                result=0
                if x<=0:
                        print("Enter a positive integer.")
                elif x==1:
                        print("fibonacci series is: 0 ")
                else: 
                        a=0
                        b=1
                        print("fibonacci series is: ")
                        print(a)
                        print(b)

                        for i in range(2,x+1):
                                next_num = a+b
                                print(next_num)
                                a=b
                                b=next_num


        case 7:
                print("palindrome problem")
                text=input("Enter a string to verify: ").lower()

                if  text == text[::-1]:
                        print(f"{text} is a Palindrome")
                else:
                        print(f"{text} is not a Palindrome")


        case 8:
                print("reverse a string")
                text=input("Enter a string to verify: ")
                print(text[::-1])


        case 9:
                print("Sum of Digits")
                num=(input("Enter a number: "))
                sum=0
                for digit in num:
                        sum=int(digit)+sum
                print(sum)


        case 10:
                print("count vowels")
                text=input("Enter a text: ").lower()
                count=0
                for letters in text:
                        if letters == "i" or letters == "e" or letters == "a" or letters == "o" or letters =="u":
                                count = count+1
                print(count)
