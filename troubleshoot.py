# input and data collection for troubleshooting
device = input("what device are you troubleshooting? ")
problem = input("what problem are you having? ")
attempted = input("what have you attempted to fix the problem? ")
# Output/display the troubleshooting case
print("--- TROUBLESHOOTING CASE ---")
print("Device:", device)
print("Problem:", problem)
print("Attempted:", attempted)
# conditional logic to provide additional information based on the problem
if problem == "down":
    print("Critical connection issue detected.")