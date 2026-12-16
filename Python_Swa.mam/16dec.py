import numpy as np
import matplotlib.pyplot as plt


 #student Names
students=np.array(["charu","om","patil","bharu" ])

marks=np.array([
    [78,85,94,82],
    [65,22,44,62],
    [70,75,84,92],
    [71,83,98,10],

])

subjects=["Python", "DSA", "ADBMS", "NT"]
print(marks)
print(subjects)

sub_avg=marks.mean(axis=0)

std_avg=marks.mean(axis=1)

print("Subject Wise average : ", sub_avg)
print("Student Wise average : ", std_avg)

#1. line graph -subjectwise average
plt.plot(
    subjects,
    sub_avg,
    color="blue",
    marker="*",
    linestyle="-",
    linewidth=2,
    markersize=8
)
plt.title("Subject wise average")
plt.xlabel("Subjects")  # what we are going to display on x axis
plt.ylabel("Average marks") # on y axis

plt.ylim(0,100)
plt.grid(True)
plt.show()


#bar Chart - student wises average
plt.bar(
    students,
    std_avg,
    color=["blue", "green","orange","purple"]
)
plt.title("Student wise Average")
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.ylim(0.100)
plt.grid(axis="y")
plt.show()

#Multiple line plots
plt.plot(subjects, marks [0], marker="o", label="charu")
plt.plot(subjects, marks [1], marker="s", label="om")
plt.plot(subjects, marks [2], marker="^", label="patil")
plt.plot(subjects, marks [3], marker="d", label="bharu")

plt.title("Subject wise student performance")
plt.xlabel("Subjects")
plt.ylabel("Marks")

plt.legend()
plt.grid(True)

plt.ylim(0,100)
plt.show()