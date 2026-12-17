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