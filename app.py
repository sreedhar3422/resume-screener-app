import streamlit as st
resumes=[{'name':'Ravi','experience':3,'skills':'Python'},{'name':'Anu','experience':0,'skills':'Java'},{'name':'Kiran','experience':2,'skills':'Python'},{'name':'Sara','experience':1,'skills':'Python'},{'name':'John','experience':5,'skills':'c++'}]
st.title('Resume Screener -5 Resumes')
selected_count=0
for person in resumes:
  if person['experience']>1 and 'Python' in person['skills']:
    st.success(person['name']+' Selected')
    st.write(f"AI Feedback {person['name']} has {person['experience']} years experience in {person['skills']}, good fit for Python role.")
    selected_count+=1
  else:
    st.error(person['name']+' Rejected')
    st.write(f"AI Feedback {person['name']} has {person['experience']} years experience in {person['skills']}, not matching for Python requirement.")
st.write('Total Selected',selected_count)
