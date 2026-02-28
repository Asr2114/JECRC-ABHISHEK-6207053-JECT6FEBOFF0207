#Subject-wise Average Marks Calculator

class Solution:

    def subject_average(self, students):
        subject_total = {}
        subject_count = {}
        ## Write your code here and don't forget to add return keyword

        for student in students:
            for subject, marks in student["marks"].items():
                subject_total[subject] = subject_total.get(subject, 0) + marks
                subject_count[subject] = subject_count.get(subject, 0) + 1

        subject_average = {}
        for subject in subject_total:
             subject_average[subject] = subject_total[subject]/ subject_count[subject]

        highest_subject = max(subject_average, key = subject_average.get)

        return [subject_average, highest_subject]


                