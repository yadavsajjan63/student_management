import csv

def ob_to_list(s):
    return s.model_dump().values()
    #return [s.stu_id, s.name, s.department, s.course, s.year, s.div, s.roll_no]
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
#print(ob_to_list(st), type(ob_to_list(st)))
def add_to_csv(l):
    with open('stu_data.csv', 'a', newline = '') as f:
        w = csv.writer(f)
        w.writerow(l)
    
#add_to_csv(ob_to_list(st))

def get_all_students():
    with open('stu_data.csv', 'r') as f:
        r = csv.reader(f)
        d = {}
        for i in r:
            d[i[0]] = {
                'stu_id':  i[0],
                'name': i[1],
                'department': i[2],
                'course': i[3],
                'year': i[4],
                'div': i[5],
                'roll_no': i[6]
            }
    
    return d
#get_all_students()


def get_stu_by_id(s):
    with open('stu_data.csv', 'r') as f:
        r = csv.reader(f)
        d = {}
        for i in r:
            if int(s) == int(i[0]):
                d[i[0]] = {
                'stu_id':  i[0],
                'name': i[1],
                'department': i[2],
                'course': i[3],
                'year': i[4],
                'div': i[5],
                'roll_no': i[6]
            }
        return d
print(get_stu_by_id(102))
