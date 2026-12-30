import csv

def ob_to_list(s):
    return [s.stu_id, s.name, s.department, s.course, s.year, s.div, s.roll_no]
class stu:
    def __init__(self):
        self.stu_id: int = 101
        self.name: str = 'raj'
        self.department: str = 'computer'
        self.course: str = 'bsc-ecs'
        self.year: int = 2
        self.div: str = 'A'
        self.roll_no: int = 3198
st = stu()
print(ob_to_list(st), type(ob_to_list(st)))
def add_to_csv(l):
    with open('stu_data.csv', 'a', newline = '') as f:
        w = csv.writer(f)
        w.writerow(l)
    
add_to_csv(ob_to_list(st))