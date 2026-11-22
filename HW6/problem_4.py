from mrjob.job import MRJob
import sys

class problem_6(MRJob):

    def mapper(self, _, line):
        # define your map method here
        if line.strip() == "":
            return
        
        parts = line.split(';')
        main_data = parts[0] 
        
        fields = main_data.split(',')
        
        if len(fields) >= 4:
            # Getting birthday
            dob = fields[3]
            birth_year = int(dob.split('-')[0])
            old = 1 if birth_year <= 1963 else 0  
            
            # Checking if born in 1963 or earlier
            s = None
            if len(fields) > 4:
                if '@' in fields[4]:
                    start_index = 5
                else:
                    start_index = 4

            if s is None or s >= len(fields):
                return
            groups = []
            for field in fields[s:]:
                field = field.strip()
                if field:
                    groups.append(field)
                if not groups:
                    return
                for group in groups:
                    yield group, old

    def reducer(self, group, values):
        # define your reduce method here.
        yield (group, sum(values))
        
if __name__ == '__main__':
    problem_6.run()