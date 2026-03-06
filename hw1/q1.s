# Declare the assembly flavor to use the intel syntax.
.intel_syntax noprefix

# Define a symbol to be exported from this file.
.global my_function

# Declare symbol type to be a function.
.type my_function, @function

# Code follows below.

my_function:
    # This code reads the first argument from the stack into EBX.
    # (If you need, feel free to edit/remove this line).
    MOV EBX, DWORD PTR [ESP + 4]

    # <<<< PUT YOUR CODE HERE >>>>
    MOV EAX, 0 # Default value to return (in case input < 1)
    CMP EBX, 1
    JL RETURN # No changes are needed - return value is 0
    
    MOV EAX, 1 # Initialization of integer to be checked 
    MOV ECX, 1 # Initialization of squre (1*1=1)
    CMP ECX, EBX 
    LOOP:
        JE RETURN # first iteration: result from CMP in line 24, any other iteration: result from CMP in line 30
        INC EAX # Next integer to be checked
        MOV ECX, EAX 
        IMUL ECX, ECX # Squre 
        CMP ECX, EBX 
        JLE LOOP  # There are still integers to be checked 

    MOV EAX, 0 # if we got here: no exact root found

    RETURN:
    # This returns from the function (call this after saving the result in EAX).
    # (If you need, feel free to edit/remove this line).
        RET
    
