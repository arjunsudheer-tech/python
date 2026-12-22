class Father:
  def father_quality(self):
    print('Hardworking')

class Mother:
  def mother_quality(self):
      print('Caring')

class Child(Father,Mother):
   def child_quality(self):
      print('Responsible')

c1 = Child()
c1.father_quality()
c1.mother_quality()
c1.child_quality()