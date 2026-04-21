import matplotlib.pyplot as plt
Col = [8000,12000,9800,11200,15500,7300]
Section = ['A','B','C','D','E','F']
plt.title("Volunteering Week Collection")
plt.axis("equal")
plt.pie(Col,labels = Section, autopct ="%5.2f%%")
plt.show()