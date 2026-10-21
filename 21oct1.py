x = "global"
def change_global():
    global x 
    x = "modified by goal"
change_global()
print(x)