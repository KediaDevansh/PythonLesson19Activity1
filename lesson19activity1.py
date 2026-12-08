n=4
guess = int(input("How much is 1+2+3+4? "))
input("Formula: One calculation. Press Enter To Run")
total = n*(n+1)//2
print("Total: ",total," steps = 1")

input("Method 2: Loops. Press Enter To run.")
for i in range(1,n+1):
    total = total+i
print("Total: ",total," steps = ",n)

input("Method 3: Double Loop. Press Enter to run.")
steps = 0
total =0
for i in range(1,n+1):
    for j in range(1,i+1):
        total = total +1
        steps = steps+1
print("Total: ",total,"Steps = ",steps, " Your Guess Was: ",guess)