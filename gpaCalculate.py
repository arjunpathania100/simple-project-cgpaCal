"""
GPA Calculator
--------------

This program calculates the GPA for a semester based on the user's input of:
- Number of subjects
- Credits for each subject
- Scores for each subject (0-10 scale)

It validates inputs to ensure:
- Number of subjects > 0
- Credits > 0
- Scores in range 0-10

It then:
1. Displays the entered data in a table format
2. Calculates the GPA (weighted average of scores)
3. Assigns a grade based on the GPA using a fixed mapping

Grading Scheme:
    10 -> O
    9 -> A+
    8 -> A
    7 -> B+
    6 -> B
    5 -> C
    <= 4 -> F
"""



#calucates gpa
def cal(credit,score):
    """
    Calculate the weighted sum of scores based on credits.

    Args:
        credit (list[int]): List of credit values for each subject.
        score (list[int]): List of scores for each subject.

    Returns:
        int: Weighted sum of scores (not divided by total credits yet).
    """
    mul=0
    for i in range(len(credit)):
        mul += credit[i]*score[i]
    return mul

#takes input
def giveInput(n,credit,score):
    """
    Collects credits and scores for each subject from user input.

    Args:
        n (int): Number of subjects.
        credit (list[int]): Empty list to store credits.
        score (list[int]): Empty list to store scores.

    Notes:
        - Ensures credits > 0
        - Ensures scores between 0 and 10
    """
    for i in range(n):
        while True:
            try:
                a = int(input(f"Enter credit for {i+1} subject: "))
                if(a<=0):
                    print('Credit should be grtr than 0')
                    continue
                b = int(input(f"Enter score for {i+1} subject: "))
                if(b<0 or b>10):
                    print('Score should be in range (0,10)')
                    continue
                credit.append(a)
                score.append(b)
                break
            except ValueError:
                print('Only numerical values are allowed')


#main execution: takes no. of Subjects
while True:
    try:
        n = int(input("Enter the number of subjects u have:"))
        if(n<=0):
            print('Number of subjects must be grtr than zero')
            continue
        break
    except ValueError:
        print('Only numerical values are allowed')

credit = []
score = []
giveInput(n,credit,score)

#prints in tabular format
print('-'*35)
print(f"{'Subjects':<10}{'Credit':<10}{'Score':<10}")
print('-'*35)
for i in range(n):
    print(f"{i+1:<10}{credit[i]:<10}{score[i]:<10}")
print('-'*35)

#Result
result = cal(credit,score)/sum(credit)

#Grades 
a = int(result)
hashMap={
    10:'O',
    9:'A+',
    8:'A',
    7:'B+',
    6:'B',
    5:'C'
}
grade = 'F' if a<=4 else hashMap[a]

#Output
print(f'Your gpa this sem is: {round(result,2)} and grade is: {grade}')

