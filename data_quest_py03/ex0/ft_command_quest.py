import sys #handle command line argument

def command_line() -> None:
    i = 1
    print("Progam name:", sys.argv[0])
    if(len(sys.argv) == 1):
        print("No arguments provided")
    else:
        print("Arguments received: ", len(sys.argv) - 1)
        while(i <= len(sys.argv) - 1):
            print(f"Arguments {i}: {sys.argv[i]}")
            i += 1
            
    print("Total arguments: ", len(sys.argv))
   
 
if __name__ == "__main__":
    print("=== Command Quest ===")
    command_line()
    
