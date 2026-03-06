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

    MOV ECX, 1 # Loop counter
    MOV EDX, 0 # holds the (n-2)'th Squarebonacci number (initialize according to n=2)
    MOV ESI, 1 # holds the (n-1)'th Squarebonacci number (initialize according to n=2)
    LOOP:
    MOV EDI, ESI # Keeping the value of the (n-1)'th Squarebonacci number for next iteration
    IMUL ESI, ESI # Squring the (n-1)'th Squarebonacci number
    IMUL EDX, EDX # Squring the (n-2)'th Squarebonacci number
    ADD ESI, EDX # Computing the n'th Squarebonacci number
    MOV EDX,EDI # (n-2) -> (n-1) 
    INC ECX 
    CMP ECX, EBX
    JNE LOOP

    MOV EAX, ESI # out of loop, means ESI holds the result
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
