#if-else
#if-elif-else
score = 85

if score >= 90:
    print("Excellent")
elif score >= 75:
    print("Very Good")
elif score >= 60:
    print("Good")
else:
    print("Needs Improvement")
    
#Nested Condition
is_authenticated = True
is_admin = False

if is_authenticated:
    if is_admin:
        print("Admin dashboard")
    else:
        print("User dashboard")
else:
    print("Please login")