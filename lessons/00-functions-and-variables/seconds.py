"""
Ask for a number of seconds. Print how many full minutes and how many leftover seconds that 
is, e.g. 135 → 2 minutes 15 seconds.
"""
def main():
    seconds=int(input("Give time in seconds: "))
    mint=minutes(seconds)
    rem_secs=remaining_seconds(seconds)
    print(f"Total minutes are {mint} minutes and {rem_secs} seconds.")
    
def minutes(seconds):
    mint=int(seconds/60)
    return mint
def remaining_seconds(seconds):
    rem_secs=seconds%60
    return rem_secs

main()