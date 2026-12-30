student_profile = dict()
internship_requirement = dict()

student_profile = {
    'name' : 'Amit',
    'CGPA' : 8.2,
    'branch' : 'Electrical engineering',
    'year' : 3,
    'internship_experience' : False,
    'skills' : ['python', 'SQL', 'Excel']
}

internship_requirement = {
    'role' : 'Data Analyst intern',
    'min_CGPA' : 7.5,
    'allowed_branches' : ['Mechanical engineering', 'Electrical engineering'],
    'allowed_years': [3,4],
    'mandatory_skills' : ['Python', 'SQL'],
    'preferred_skills' : ['Power BI']
 
}

print(student_profile['name'])
print(student_profile['CGPA'])
print(student_profile['skills'])
print(internship_requirement['min_CGPA'])