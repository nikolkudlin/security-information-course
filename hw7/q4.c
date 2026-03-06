#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/ptrace.h>
#include <sys/types.h>
#include <sys/wait.h>
#include <unistd.h>
#include <sys/user.h>

int pid = 0x12345678;

int main(int argc, char **argv) {
    struct user_regs_struct regs;
    int status;
    // Make the malware stop waiting for our output by forking a child process:
    if (fork() != 0) {
        // Kill the parent process so we stop waiting from the malware
        return 0;
    } else {
        // Close the output stream so we stop waiting from the malware
        fclose(stdout);
    }

    if (ptrace(PTRACE_ATTACH, pid, NULL, NULL) == -1) {  // Attach to the process
      perror("attach");
      return 1;
    }
    
    waitpid(pid, &status, 0);  // Wait for the process to stop
    if (WIFEXITED(status)) { return 0; }  // Abort if the process exits
    
    if (ptrace(PTRACE_SYSCALL, pid, NULL, NULL) == -1) {  // Trace syscalls
        perror("syscall");
        return 1;
    } 
      
    while(1) {
        
        waitpid(pid, &status, 0);  // Wait for syscall entry/exit
        if (WIFEXITED(status)) { return 0; }  // Abort if the process exits
        
        if (ptrace(PTRACE_GETREGS, pid, NULL, &regs) == -1) {  // Get registers info
          perror("getregs");
          return 1;
        }  
        
        if (regs.orig_eax == 3) { // read() syscall
            regs.eax = -1; // Return value indicates failure
            if (ptrace(PTRACE_SETREGS, pid, NULL, &regs) == -1) {  // Set registers
                perror("setregs");
                return 1;
            }   
        }
        if (ptrace(PTRACE_SYSCALL, pid, NULL, NULL) == -1) { // Resume syscall until exit  or Continue to next syscall entry
          perror("syscall");
          return 1;
        } 
    }

    return 0;
}
