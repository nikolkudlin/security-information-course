#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <sys/ptrace.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>

int pid = 0x12345678;
int address = 0x11223344;
int data = 0x55667788;

int main() {
    
    if (ptrace(PTRACE_ATTACH, pid, NULL, NULL) == -1) {  // Attach to the process
      perror("attach");
      return 1;
    }
    int status;
    waitpid(pid, &status, 0);  // Wait for the process to stop
    if (WIFEXITED(status)) { return 0; }  // Abort if the process exits
    
    if (ptrace(PTRACE_POKETEXT, pid, (void *) address, (void *) data) == -1) {  
      perror("poketext");
      return 1;
    }   
    
    if (ptrace(PTRACE_DETACH, pid, NULL, NULL) == -1) {  // Detach when done
      perror("detach");
      return 1;
    }

    return 0;
}
