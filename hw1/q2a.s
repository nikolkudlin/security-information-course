# Declare the assembly flavor to use the intel syntax.
.intel_syntax noprefix

# Define a symbol to be exported from this file.
.global my_function

# Declare symbol type to be a function.
.type my_function, @function

# Code follows below.

my_function:
    # <<<< PUT YOUR CODE HERE >>>>

    # Prologue
    PUSH EBP # Saving initial value of EBP
    MOV EBP, ESP #Saving initial value of ESP in EBP

    MOV EBX, [EBP+8] # EBX holds the argument

    # Base case 1:
    CMP EBX, 0
    JLE RETURN_0

    # Base case 2:
    CMP EBX, 1
    JE RETURN_1

    # Computing the (n-1)'th Squarebonacci number
    MOV EAX, EBX # Using EAX to hold the argument
    SUB EAX, 1 # n-1               
    PUSH EAX # Pushing the argument (n-1) to the stack
    CALL my_function
    ADD ESP, 4 # Cleaning the stack (One argument)
    MOV ECX, EAX # ECX holds the (n-1)'th Squarebonacci number 
    PUSH ECX # ECX might change trough out the recursion, so it need to be saved on the stack

    # Computing the (n-2)'th Squarebonacci number
    MOV EBX, [EBP+8] # n (EBX not necessarily holds n in this point)
    MOV EAX, EBX # Using ECX to hold the argument            
    SUB EAX, 2  # n-2             
    PUSH EAX # Pushing the argument (n-2) to the stack
    CALL my_function
    ADD ESP, 4 # Cleaning the stack (One argument)
    
    # Computing the final result
    IMUL EAX, EAX # Squring the (n-2)'th Squarebonacci number
    POP ECX # Recoviring the (n-1)'th Squarebonacci number
    IMUL ECX, ECX # Squring the (n-1)'th Squarebonacci number
    ADD EAX, ECX
    JMP EPILOGUE

    RETURN_0:
        MOV EAX, 0
        JMP EPILOGUE
    
    RETURN_1:
        MOV EAX, 1
    
    EPILOGUE:
        MOV ESP, EBP # ESP goes back to initial value  
        POP EBP # Setting EBP to it's initial value
        RET
