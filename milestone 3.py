class Student

  def _init_(self, name, student_id, grade):
        self.name = name
        self.student_id = student_id
        self.grade= grade
        self._grade= self._grade

  def get_grade(self):
   return list(self.__grades)

  def add_grade(self):
     if 0>=grade<=100:
        return "N/A"

  def calculate_grade(self):
     avg= sum(self._grades)/len(self._grades)
        if avg>=90:
           return "A"
        if avg>= 80:
           return "B"
        if avg>= 70:
           return "C"
        if avg>= 60:
           return "D"
           else:
             return "F"

  def calculate_average(self):
      if len(self.__grades)==0:
         return 0

  def display_info(self):
      print(self.name)
      print(self.student_id)
      print(self.grade)
      print(self.__grades)