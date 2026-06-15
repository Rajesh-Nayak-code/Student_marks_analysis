import numpy as np
class Student:
    def __init__(self,marks):
        self.marks=marks
        self.__arr=np.array(self.marks)
    def get_result(self):
        return f"total marks obtained : {np.sum(self.__arr)} out of {len(self.__arr)*100} "
obj=Student([90,90,98,99,97])
print(obj.get_result())
