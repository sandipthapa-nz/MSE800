def getGrades(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"

scoreList =input("Enter the scores in the format [score1, score2, score3...]: ")

# remove the brackets and split the string into a list of scores
cleanedScores = scoreList.strip('[]').split(',')
finalScores = [float(score) for score in cleanedScores]

# convert scores into floats and classify them into grades
grades = [getGrades(score) for score in finalScores]

# print each score with its corresponding grade
for i in range(len(finalScores)):
    print(f"Score: {finalScores[i]:.1f} --> Grade: {grades[i]}")