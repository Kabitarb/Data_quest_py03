import sys
        
def score_analytics() -> None:
    new_list = []
    i = 1
    try:
        if (len(sys.argv) >= 2):
            while(sys.argv and i <= len(sys.argv) -1):
                new_list.append(int(sys.argv[i]))
                i += 1
        
            print(f"Scores processed: {new_list}\n"
              f"Total players: {len(sys.argv) - 1}\n"
              f"Total score: {sum(new_list)}\n"
              f"Agerage score: {sum(new_list)/(len(sys.argv) - 1)}\n"
              f"High score: {max(new_list)}\n"
              f"Low score: {min(new_list)}\n"
              f"Score range: {max(new_list) - min(new_list)}")
        else:
            int(" ")                  
    except ValueError:
        j = i
        if( len(sys.argv) >= 2):
            while(j <= len(sys.argv) -1):
                print(f"Invalid parameter: '{sys.argv[j]}'")
                j += 1
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
       
    
if __name__ == "__main__":
    print("=== Player Score Analytics ===")
    score_analytics()