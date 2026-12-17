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

# Scatter plot - student performance
# scatter plot-student performance
plt.scatter(
    sub_avg,
    sub_avg[:5],
    color="orange",
    s=100
)
plt.title("Scatter plot demonstration")
plt.xlabel("Subject average")
plt.ylabel("Student average")

plt.grid(True)
plt.show()

# Scatter plot2
study_hrs = np.array([1, 2, 3, 4, 5, 6, 7])
stud_marks = np.array([40, 78, 56, 85, 60, 96, 74])
plt.scatter(study_hrs, stud_marks, color="green")
plt.title("Study hours vs marks")
plt.xlabel("Study hours")
plt.ylabel("Marks")
plt.grid(True)  
plt.show()

# Histogram
all_marks = marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("Distribution of students marks")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.show()

#histogram
all_marks = marks.flatten() #converts 2 dimensional array to 1D
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"  
)
plt.title("distribution of student marks ")
plt.xlabel("marks")
plt.ylabel(" frequency")

plt.show()

