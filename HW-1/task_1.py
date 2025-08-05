def print_git_hub_sequence():
    """   
    For every single number in the range 1 to 100 ->
        if n % 3 == 0 => "git",
        if n % 5 == 0 => "hub",
        if both 3 and 5 => "github",
        Otherwise, we print n
    """
    for n in range(1, 101): # upper bound is exclusive - for that reason we use 101, instead of 100
        if (n % 3 == 0 and n % 5 == 0):
            print("github")
        elif (n % 3 == 0):
            print("git")
        elif (n % 5 == 0):
            print("hub")
        else:
            print(n)


# Run the function (no parameters needed)
print_git_hub_sequence()