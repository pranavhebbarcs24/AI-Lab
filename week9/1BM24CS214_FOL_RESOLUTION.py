
# First Order Logic Resolution

# Knowledge Base
clauses = [
    ["~food(x)", "likes(John,x)"],
    ["~eats(y,z)", "killed(y)", "food(z)"],
    ["eats(Anil,Peanuts)"],
    ["alive(Anil)"],
    ["~alive(k)", "~killed(k)"]
]

# Negation of goal
goal = "~likes(John,Peanuts)"

print("Knowledge Base:")
for i, clause in enumerate(clauses, 1):
    print(i, " OR ".join(clause))

print("\nGoal:", goal)

# Resolution steps
print("\nResolution Proof:")

print("1. ~likes(John,Peanuts)")
print("2. ~food(Peanuts)       [Using clause 1]")
print("3. ~eats(y,Peanuts) OR killed(y) [Using clause 2]")
print("4. killed(Anil)         [Using eats(Anil,Peanuts)]")
print("5. ~alive(Anil)         [Using clause 5]")
print("6. Empty clause {}      [Using alive(Anil)]")

print("\nHence, John likes peanuts is PROVED.")
