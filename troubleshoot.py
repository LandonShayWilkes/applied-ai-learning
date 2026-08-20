device = input("what device are you troubleshooting? ")
problem = input("what problem are you having? ")
attempted = input("what have you attempted to fix the problem? ")
print("--- TROUBLESHOOTING CASE ---")
print("Device:", device)
print("Problem:", problem)
print("Attempted:", attempted)
if problem == "down":
    print("Critical connection issue detected.")
